"""Sohbette seçilen 2–6 Kasım menüsünün uygulamaya bir kez yüklenmesi."""
from __future__ import annotations

import json
from datetime import date, timedelta

import app.seed_import as seed_import
from app.db.models import MealPlan, MealPlanItem, SessionState, WeeklyPlanningSession
from app.memory.rules import validate_session
from app.planner.dates import week_end
from app.recipes.importer import IngredientInput, RecipeInput
from app.recipes.service import RecipeService
from app.shopping.service import ShoppingListService

SEED = json.loads((seed_import.SEED_DIR / "menu-2026-11-02.json").read_text(encoding="utf-8"))
WEEK = date(2026, 11, 2)


def existing_draft(db):
    service = RecipeService(db)
    taco = service.upsert_recipe(RecipeInput(name="Chicken Caesar Smash Taco", category="main",
                                             ingredients=[IngredientInput(name="tavuk", quantity=500, unit="g")]))
    session = WeeklyPlanningSession(week_start=WEEK, week_end=week_end(WEEK), state=SessionState.AWAITING_APPROVAL)
    db.add(session)
    db.flush()
    plan = MealPlan(session=session, status="draft")
    db.add(plan)
    db.flush()
    for day in range(7):
        plan.items.append(MealPlanItem(date=WEEK + timedelta(days=day), meal_slot="dinner_main", recipe_id=taco.id))
    plan.items.append(MealPlanItem(date=WEEK, meal_slot="hafta_meze_1", recipe_id=taco.id))
    db.commit()
    return session


def test_menu_recipes_and_shopping_list_are_loaded(db, settings, tmp_path):
    session = existing_draft(db)

    summary = seed_import.apply_seed(db, settings.model_copy(update={"data_dir": tmp_path}), SEED)

    assert "16 tarif" in summary and "onaylı" in summary and "uyarı" not in summary
    db.refresh(session)
    assert session.state == SessionState.APPROVED
    items = session.meal_plan.items
    by_day = {}
    for item in items:
        by_day.setdefault(item.date, []).append(item.recipe.name)
    assert by_day[WEEK] [0:1] and "Ballı-Soyalı Susamlı Fırın Tavuk" in by_day[WEEK]
    assert by_day[WEEK + timedelta(days=4)] == ["Dana Fajita Dürüm", "Meksika Usulü Mısır Salatası (Esquites)"]
    # Hafta sonu PDF'teki menüde yok: boşaltılır ki alışveriş listesi PDF'le aynı olsun.
    assert WEEK + timedelta(days=5) not in by_day and WEEK + timedelta(days=6) not in by_day
    mezes = sorted((i.meal_slot, i.recipe.name) for i in items if i.meal_slot.startswith("hafta_"))
    assert [name for _, name in mezes] == SEED["mezeler"]
    for item in items:
        if item.recipe.name in {r["ad"] for r in SEED["tarifler"]}:
            assert item.recipe.ingredients and item.recipe.instructions
            assert item.recipe.nutrition and item.recipe.nutrition.calories_kcal
    validate_session(db, session, settings)  # ana yemekler gerçekten ana yemek
    shopping = {i.name for i in ShoppingListService(db, settings).generate(session.meal_plan)}
    assert {"mezgit fileto", "hindi göğsü (ince dilim)", "süzme yoğurt"} & shopping


def test_seed_is_applied_only_once(db, settings, tmp_path, monkeypatch):
    # Gelecek bir haftaya kaydırılmış kopya: tarih geçtiği için atlanmasın.
    shift = timedelta(weeks=520)
    data = dict(SEED, id="deneme", hafta_baslangic=(WEEK + shift).isoformat(),
                gunler={(date.fromisoformat(d) + shift).isoformat(): m for d, m in SEED["gunler"].items()}, bos_gunler=[])
    seeds = tmp_path / "seed"
    seeds.mkdir()
    (seeds / "deneme.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    monkeypatch.setattr(seed_import, "SEED_DIR", seeds)
    configured = settings.model_copy(update={"data_dir": tmp_path / "data"})

    class Factory:
        def __call__(self):
            return self

        def __enter__(self):
            return db

        def __exit__(self, *exc):
            return False

    assert len(seed_import.apply_pending(configured, Factory())) == 1
    assert seed_import.apply_pending(configured, Factory()) == []
    assert json.loads((tmp_path / "data" / "ice_aktarilanlar.json").read_text()) == ["deneme"]


def test_menu_follows_the_house_bans(db, settings, tmp_path):
    """Kullanıcının kalıcı yasakları: zencefil, zerdeçal, somon, zahter, kabak, acı."""
    from app.memory.preferences import PreferenceService
    from app.memory.rules import MealRules

    for ban in ("zencefil kullanma", "zerdeçal kullanma", "somon kullanma", "zahter kullanma", "kabak kullanma", "acı kullanma"):
        PreferenceService(db).add(ban)
    fix = json.loads((seed_import.SEED_DIR / "menu-2026-11-02-kurallar.json").read_text(encoding="utf-8"))
    summary = seed_import.apply_seed(db, settings.model_copy(update={"data_dir": tmp_path}), fix)
    assert "16 tarif güncellendi" in summary
    rules = MealRules.from_db(db)
    assert rules.excluded, "yasaklar okunamadı"
    service = RecipeService(db)
    for row in fix["tarifler"]:
        assert not rules.excludes(service.find_recipe(row["ad"])), row["ad"]
    assert db.query(WeeklyPlanningSession).count() == 0  # plana dokunmaz


def test_november_9_menu_is_loaded_alcohol_free_with_the_rule(db, settings, tmp_path):
    """9–13 Kasım: hafta sonu yok, 5 meze, alkol yok; "alkol kullanma" kuralı da eklenir."""
    from app.memory.preferences import PreferenceService
    from app.memory.rules import MealRules

    for ban in ("zencefil kullanma", "zerdeçal kullanma", "somon kullanma", "zahter kullanma", "kabak kullanma", "acı kullanma"):
        PreferenceService(db).add(ban)
    data = json.loads((seed_import.SEED_DIR / "menu-2026-11-09.json").read_text(encoding="utf-8"))
    configured = settings.model_copy(update={"data_dir": tmp_path})

    summary = seed_import.apply_seed(db, configured, data)

    assert "15 tarif" in summary and "5 meze" in summary and "onaylı" in summary and "uyarı" not in summary
    assert "yeni kural: alkol kullanma" in summary
    rules = MealRules.from_db(db)
    assert {"sarap", "bira", "alkol"} <= rules.excluded
    service = RecipeService(db)
    for row in data["tarifler"]:
        assert not rules.excludes(service.find_recipe(row["ad"])), row["ad"]
    # O haftanın taslağı yokken de plan gerçekten kaydedilir (önbellekten değil, veritabanından).
    assert db.query(MealPlanItem).join(MealPlan).join(WeeklyPlanningSession).filter(
        WeeklyPlanningSession.week_start == date(2026, 11, 9)).count() == 15
    db.expire_all()
    session = db.query(WeeklyPlanningSession).filter_by(week_start=date(2026, 11, 9)).one()
    assert session.state == SessionState.APPROVED
    days = {i.date for i in session.meal_plan.items if not i.meal_slot.startswith("hafta_")}
    assert days == {date(2026, 11, 9) + timedelta(days=d) for d in range(5)}
    validate_session(db, session, configured)
    shopping = {i.name for i in ShoppingListService(db, configured).generate(session.meal_plan)}
    assert {"kuzu incik", "mezgit fileto"} <= shopping
    # İkinci kez uygulanınca kural çoğalmaz.
    assert "yeni kural" not in seed_import.apply_seed(db, configured, data)
    assert PreferenceService(db).hard_rules().count("alkol kullanma") == 1


def test_alcohol_ban_does_not_catch_lookalike_words():
    from types import SimpleNamespace

    from app.memory.rules import MealRules

    rules = MealRules.parse(["alkol kullanma"])

    def recipe(name, *ingredients):
        return SimpleNamespace(name=name, protein_type=None, aliases=[], tags=[],
                               ingredients=[SimpleNamespace(ingredient=SimpleNamespace(name=i)) for i in ingredients])

    assert rules.excludes(recipe("Şaraplı Dana Yahni", "dana"))
    assert rules.excludes(recipe("Fish and Chips", "mezgit", "bira"))
    assert not rules.excludes(recipe("Roma Domatesli Çin Usulü Tavuk", "roma domatesi", "tavuk"))


def test_november_16_easy_menu_is_loaded(db, settings, tmp_path):
    """16–20 Kasım (kolay hafta): hafta sonu yok, 4 meze, ev kurallarına uygun."""
    from app.memory.preferences import PreferenceService
    from app.memory.rules import MealRules

    for ban in ("zencefil kullanma", "zerdeçal kullanma", "somon kullanma", "zahter kullanma", "kabak kullanma",
                "acı kullanma", "alkol kullanma"):
        PreferenceService(db).add(ban)
    data = json.loads((seed_import.SEED_DIR / "menu-2026-11-16.json").read_text(encoding="utf-8"))
    configured = settings.model_copy(update={"data_dir": tmp_path})

    summary = seed_import.apply_seed(db, configured, data)

    assert "14 tarif" in summary and "4 meze" in summary and "onaylı" in summary and "uyarı" not in summary
    assert "yeni kural" not in summary  # alkol kuralı zaten vardı
    rules = MealRules.from_db(db)
    service = RecipeService(db)
    for row in data["tarifler"]:
        assert not rules.excludes(service.find_recipe(row["ad"])), row["ad"]
    db.expire_all()
    session = db.query(WeeklyPlanningSession).filter_by(week_start=date(2026, 11, 16)).one()
    assert session.state == SessionState.APPROVED and len(session.meal_plan.items) == 14
    names = {i.recipe.name for i in session.meal_plan.items}
    assert {"Fırında Sebzeli Kuzu İncik", "Ballı-Hardallı Kemiksiz Piliç Tava"} <= names
    shopping = {i.name for i in ShoppingListService(db, configured).generate(session.meal_plan)}
    assert {"kuzu incik", "kemiksiz tavuk but", "mezgit fileto", "labne"} <= shopping


def test_november_30_menu_is_loaded_for_three_days_without_mezes(db, settings, tmp_path):
    """30 Kasım – 2 Aralık: üç gün (her günde salata), meze yok, Çarşamba kinoa; Perşembe–Pazar boş.
    İlk sürüm sunucuya mezeleriyle yüklenmiş olsa bile `mezeler: []` onları kaldırır."""
    from app.memory.preferences import PreferenceService
    from app.memory.rules import MealRules

    for ban in ("zencefil kullanma", "zerdeçal kullanma", "somon kullanma", "zahter kullanma", "kabak kullanma",
                "acı kullanma", "alkol kullanma"):
        PreferenceService(db).add(ban)
    data = json.loads((seed_import.SEED_DIR / "menu-2026-11-30.json").read_text(encoding="utf-8"))
    configured = settings.model_copy(update={"data_dir": tmp_path})
    # Önceki sürüm: aynı hafta, mezeli, Çarşamba pilavlı.
    old = json.loads(json.dumps(data))
    old["id"] = "menu-2026-11-30"
    old["mezeler"] = ["Tahinli Piyaz"]
    old["tarifler"].append({"ad": "Tereyağlı Pirinç Pilavı", "kategori": "side", "malzemeler": ["2 su bardağı pirinç"],
                            "hazirlanis": "1. Pişirin."})
    old["gunler"]["2026-12-02"][1] = {"slot": "dinner_side", "tarif": "Tereyağlı Pirinç Pilavı"}
    seed_import.apply_seed(db, configured, old)

    summary = seed_import.apply_seed(db, configured, data)

    assert data["id"] == "menu-2026-11-30-v2" and data["mezeler"] == []
    assert "9 tarif" in summary and "9 öğün" in summary and "0 meze" in summary and "uyarı" not in summary
    rules = MealRules.from_db(db)
    service = RecipeService(db)
    for row in data["tarifler"]:
        assert not rules.excludes(service.find_recipe(row["ad"])), row["ad"]
    db.expire_all()
    session = db.query(WeeklyPlanningSession).filter_by(week_start=date(2026, 11, 30)).one()
    assert session.state == SessionState.APPROVED
    assert not [i for i in session.meal_plan.items if i.meal_slot.startswith("hafta_")]
    days = {}
    for item in session.meal_plan.items:
        days.setdefault(item.date, {})[item.meal_slot] = item.recipe.name
    assert set(days) == {date(2026, 11, 30) + timedelta(days=d) for d in range(3)}
    assert all(set(slots) == {"dinner_main", "dinner_side", "dinner_salad"} for slots in days.values())
    assert days[date(2026, 11, 30)]["dinner_main"] == "Silivri Usulü Köfte"
    assert days[date(2026, 12, 1)]["dinner_main"] == "Çevirme Usulü Fırında Bütün Tavuk"
    assert days[date(2026, 12, 2)]["dinner_side"] == "Limonlu-Maydanozlu Kinoa"
    shopping = {i.name for i in ShoppingListService(db, configured).generate(session.meal_plan)}
    assert {"dana kıyma", "bütün tavuk", "mezgit fileto", "kinoa"} <= shopping
    assert "pirinç" not in shopping


def test_december_7_menu_has_soup_every_day(db, settings, tmp_path):
    """7–11 Aralık: her gün çorba + ana + yan + salata; meze yok; hafta sonu boş."""
    from app.config import course_role
    from app.memory.preferences import PreferenceService
    from app.memory.rules import MealRules

    for ban in ("zencefil kullanma", "zerdeçal kullanma", "somon kullanma", "zahter kullanma", "kabak kullanma",
                "acı kullanma", "alkol kullanma"):
        PreferenceService(db).add(ban)
    data = json.loads((seed_import.SEED_DIR / "menu-2026-12-07.json").read_text(encoding="utf-8"))
    configured = settings.model_copy(update={"data_dir": tmp_path})

    summary = seed_import.apply_seed(db, configured, data)

    assert "20 tarif" in summary and "20 öğün" in summary and "0 meze" in summary and "uyarı" not in summary
    rules = MealRules.from_db(db)
    service = RecipeService(db)
    for row in data["tarifler"]:
        assert not rules.excludes(service.find_recipe(row["ad"])), row["ad"]
    db.expire_all()
    session = db.query(WeeklyPlanningSession).filter_by(week_start=date(2026, 12, 7)).one()
    assert session.state == SessionState.APPROVED
    roles = {}
    for item in session.meal_plan.items:
        roles.setdefault(item.date, set()).add(course_role(item.meal_slot))
        if course_role(item.meal_slot) == "soup":
            assert item.recipe.category == "soup"
    assert roles == {date(2026, 12, 7) + timedelta(days=d): {"soup", "main", "side", "salad"} for d in range(5)}
    shopping = {i.name for i in ShoppingListService(db, configured).generate(session.meal_plan)}
    assert {"kırmızı mercimek", "kuru fasulye", "mezgit fileto", "dana kıyma", "dana kuşbaşı", "tavuk but"} <= shopping


def test_december_14_menu_is_tuesday_to_friday_without_mezes(db, settings, tmp_path):
    """15–18 Aralık: Salı–Cuma, her gün çorba + ana + yan (+ salata), meze yok; Pazartesi ve hafta sonu boş."""
    from app.config import course_role
    from app.memory.preferences import PreferenceService
    from app.memory.rules import MealRules

    for ban in ("zencefil kullanma", "zerdeçal kullanma", "somon kullanma", "zahter kullanma", "kabak kullanma",
                "acı kullanma", "alkol kullanma"):
        PreferenceService(db).add(ban)
    data = json.loads((seed_import.SEED_DIR / "menu-2026-12-14.json").read_text(encoding="utf-8"))
    configured = settings.model_copy(update={"data_dir": tmp_path})

    summary = seed_import.apply_seed(db, configured, data)

    assert "16 tarif" in summary and "16 öğün" in summary and "0 meze" in summary and "uyarı" not in summary
    rules = MealRules.from_db(db)
    service = RecipeService(db)
    for row in data["tarifler"]:
        assert not rules.excludes(service.find_recipe(row["ad"])), row["ad"]
    # Çorbalarda tereyağı yok (kullanıcı: "çorbalar tereyağsız, az yağlı").
    for row in data["tarifler"]:
        if row["kategori"] == "soup":
            assert not any("tereyağ" in line for line in row["malzemeler"]), row["ad"]
    db.expire_all()
    session = db.query(WeeklyPlanningSession).filter_by(week_start=date(2026, 12, 14)).one()
    assert session.state == SessionState.APPROVED
    assert not [i for i in session.meal_plan.items if i.meal_slot.startswith("hafta_")]
    days = {}
    for item in session.meal_plan.items:
        days.setdefault(item.date, {}).setdefault(course_role(item.meal_slot), []).append(item.recipe.name)
    assert set(days) == {date(2026, 12, 15) + timedelta(days=d) for d in range(4)}
    assert days[date(2026, 12, 17)]["main"] == ["Fırında Karnıyarık"]
    assert sorted(days[date(2026, 12, 17)]["side"]) == ["Cacık", "Tereyağlı Bulgur Pilavı"]
    assert days[date(2026, 12, 18)]["main"] == ["Tas Kebabı"]
    assert days[date(2026, 12, 18)]["side"] == ["Limonlu Buharda Brokoli ve Havuç"]
    shopping = {i.name: i for i in ShoppingListService(db, configured).generate(session.meal_plan)}
    assert {"dana kıyma", "dana kuşbaşı", "kemiksiz tavuk but", "ıspanak", "patlıcan"} <= set(shopping)
    assert shopping["patates"].quantity is not None
