# 02 · South Indian Cuisine & Recipe Research Database

**Stage 1B deliverable 2 · Domain C**
Culinary content is established cultural knowledge compiled from verified regional-food literature ([S54]–[S58], [S61]) and cross-checked against IFCT food composition ([S3]) where nutritional claims appear. Per-dish nutrition *estimates* live in doc 03 (all labeled engineering estimates). This database is the seed for the Stage 1B/1C recipe library (methodology §3): every entry is a candidate canonical record.

---

## 1. The grammar of a Tamil meal (foundation for plan design)

A traditional full lunch/dinner plate is **not one dish — it is a composition**:

| Component | Tamil | Role | Typical examples |
|---|---|---|---|
| Staple (energy anchor) | saadam / sadam | Carbohydrate base | Rice (default), kanji, koozh, puttu, idli, dosa, chapati (modern/urban) |
| Lentil-vegetable stew | sambar / kuzhambu | Protein + veg + sour-savoury gravy | kozhambu, paruppu uzhunnu, mor kuzhambu |
| Thin spiced broth | rasam | Digestive, hydration; tamarind + tomato add vitamin C, supporting non-heme iron absorption from the meal [S38] | pepper rasam, milagu rasam, garlic rasam, tomato rasam, kollu rasam |
| Coarse lentil-vegetable stir-fry | kootu | Fibre + protein + texture (grainy, coconut-podi) | beans kootu, thakkali kootu, vazhakkai kootu |
| Dry vegetable stir-fry | poriyal / thoran / kizhangu varuval | Volume, micronutrients, texture | beans poriyal, carrot poriyal, potato varuval |
| Condensed intensity | thokku / thuvayal / pickle / podi | Flavour punch in small quantities | lemon thokku, vellai pungi (garlic), milagai podi, ellu chutney |
| Cooling / digestive | curd, majjiga, mor, panakam | Fat + calcium + palate reset | plain curd, curry-leaves tadka curd |
| Crunch (optional) | appalam, podi vada, mixture | Texture celebration | appalam with rasam |

**Design principle (from the approved methodology):** the shared family menu rotates *within* this grammar — every lunch/dinner keeps staple + sambar/rasam + kootu/poriyal + condiment + curd, so the meal *feels* traditional while protein/fibre/oil are tuned per member. Non-veg proteins slot into the sambar/kuzhambu positions (meen kuzhambu, chicken chettinad, egg roast) or as standalone curries.

## 2. Tamil Nadu regional cuisines

### 2.1 Home-style Tamil (the neutral baseline — "our food")
- **Profile:** rice-centric; tamarind + tomato souring; sambar/rasam daily; coconut-based chutneys; groundnut or gingelly oil; sundal/kootu as dal-vegetable hybrids; pickle + appalam accents.
- **Signature dishes:** sambar sadam, paruppu sadam, mor kuzhambu, lemon rice (chitranna), tamarind rice (puli sadam), curd rice (thayir sadam), beans/brinjal poriyal, koottu, milagai podi sadam (pickle-rice), thattu/kozhu, pongal (ven/iluppai), kaaru+sadham combo.
- **Nutrition notes:** high GI staple dominance if accompaniments are thin; the fix is portion geometry + accompaniment volume (methodology §5.5), not dish elimination.

### 2.2 Kongu Nadu cuisine — **Salem's own culinary region** ✅ highest priority for this family
Western/north-western TN (Coimbatore, Erode, Namakkal, Salem, Attur, Mettur, Palladam, Tiruppur belt) [S56][S57][S58].
- **Terroir ingredients:** millets (ragi/kezhvaragu, jonna/corn, kambu, samai, cholam, varagu), maize, short-grain ponni rice, **groundnut, gingelly (sesame) oil, dry ginger, roasted turmeric, copra/dry coconut**, country tomatoes, **shallots (small onions) as a starring allium**, horse gram (**kollu** — typically for rasam), pond fish, country fowl (nattu kozhi), turmeric rhizomes, palm jaggery, seasonal foraged/farmed greens [S57][S58].
- **Technique signatures:** **no marination** tradition (ingredients speak as-is); hand-pounded spice pastes and podis; mud-pot millet preparations; kalli dumplings churned with a big ladle; wood/charcoal slow cooking; spice levels toning down relative to Chettinad [S58].
- **Signature dishes:** jonna rotti, ragi mudade/ragi muddane, ragi satte, **kambu dosa & kambu kali**, koozh (jowar/ragi/maize porridge — historic staple), ellu neer & ellu urundai (sesame-jaggery, winter), **nattu kozhi kozhambu** (country chicken with shallots, tomato, coconut), **pallipalayam chicken** (shallot-heavy, coconut slices), kudal kulambu (goat-intestine curry — festival), **kadamba sambar** (seasonal-vegetable festival sambar), ulundhu kali (rice-urad-fenugreek with gingelly oil + palm jaggery), **ariseemparuppu / arisi parappu sadam** (rice-lentil pulao-like tempering), kollu rasam, banana-flower rice (ponni + peanuts + shallots + coconut), kaalaan (mushroom in spicy broth), opputtu (Kongu sweet: rice-chickpea-jaggery-ghee preparation [S56]), Veeran soru (rice with thick saaru — wedding dish), muttai paniyara kuzhambu (egg-kofta-style curry) [S57].
- **Nutrition characteristics:** millet-based breakfasts/snacks are high-fibre, high-mineral (ragi calcium; jowar/sesame iron); groundnut & sesame bring fat and zinc; kollu (horse gram) is a traditional high-iron legume; koozh is hydration + fibre. **This region gives the family menu its Kongu rotation slots — authentic, seasonal, affordable** (methodology §3.2 regional expansion).

### 2.3 Chettinad cuisine — the spice-deep tradition ✅
Southern TN (Sivaganga district; Nattukottai Chettiar merchant kitchens) [S54].
- **Profile:** **black pepper as the signature heat** (often over red chilli); whole-spice masalas **dry-roasted and stone-ground fresh per dish** — coriander, pepper, fennel, star anise, cinnamon, clove, kalpasi (stone flower, a lichen), marathi mokku; roasted coconut for body; tamarind + tomato cutting richness; shallots + garlic as deep base; **manchatti (wood-fire clay pot)** slow cooking; semi-dry, clinging gravies [S54][S55].
- **Signature dishes:** chicken Chettinad (kozhi Chettinad — black-pepper-forward), pepper mutton, stone-ground (veru-iral) masala gravies, Chettinad kuzhambu variants, parotta (Malayali-Chettinad crossover), briyani forms, vadai/coconut chutney breakfasts.
- **Technique note (verified, [S55]):** dry-roast whole spices + coconut → cool → grind to paste → fry paste in oil until oil separates (5–6 min) → simmer to clinging gravy. Roasting releases oils and builds the smoky depth pre-ground powder cannot.
- **Nutrition characteristics:** spice-rich (metabolically active compounds — piperine boosts curcumin bioavailability [S40]); gravies use moderate oil for texture; coconut adds MCT-type fat + flavour; not inherently unhealthy — portion and oil discipline apply as everywhere.

### 2.4 Chola / Kaveri-delta cuisine
Rice heartland (Thanjavur, Ariyalur, Karur side): intense rice culture — **rice + karu/kuzhambu combinations**, meen kuzhambu (river/marine fish gravies), paruppu-based sadams, jaggery-sesame sweets, banana-leaf temple cuisine, rice-foregrounded, fish-heavy near delta, vegetarian temple tradition. *Research note: verify dish-level detail against district cookbooks in Stage 1C.*

### 2.5 Coastal cuisine (Chennai–Nagercoil belt, NaNadettai?/Kanyakumari)
- **Profile:** fish & seafood forward — **meen kuzhambu, meen pollichathu (banana-leaf baked), nethili (anchovy) fry, mathi (sardine) roast/curry, prawn poriyal/curry**; coconut in many forms (fresh, roasted, milk); rice + kanji breakfasts; Christian-coast influence (appam, puttu, vadai, idiyappam breakfasts); Kerala-border dishes cross over.
- **Nutrition characteristics:** small fish (sardine/anchovy) eaten whole = **exceptional calcium** (S. longiceps ≈1027 mg Ca/100 g whole-with-bones in one analysis [S41]; IFCT-basis values ~42 mg/100 g for sardine generally [S43] — basis matters, both recorded), B12, selenium, iodine, omega-3 [S42]. **Coastal small-fish dishes are the family's cheapest micronutrient-dense protein** (price-per-protein computed monthly per methodology §6/R6).

### 2.6 Iyer / Iyengar (Brahmin) home cuisine
- **Profile:** strict-veg sambar-sadham grammar; **sambar (with vegetable variety), rasam (milagu, tomato variants), sadams** — lemon, tamarind (puli), curd (thayir), tomato (thakkali), brinjal (kathirikkai), paruppu; **thuvayal/thokku** condiments; payasam & ada pradhaman sweets; onion-free variants in Iyer sub-tradition (tamasic avoidance) — spice via pepper, cumin, coriander, curry leaf.
- **Nutrition notes:** high legume frequency (sambar/rasam daily) — protein-friendly; B12 relies on dairy (lacto-veg pattern → B12 risk per [S48]–[S50]); onion-free variants change gravy body (coconut/dal thickening compensates).

### 2.7 Tamil Muslim cuisine
- **Profile:** **Dindigul-style mutton/chicken briyani** (short-grain seeraga samba/jeerakasala rice, meat layered, dum-cooked, rose water/pandan aroma), dum-cooked rice-and-meat one-pots, mutton roasts, egg preparations, payasam varieties, Irani-style chai, parotta culture.
- **Integration value:** dum/briyani-format one-pots are **weekend-friendly, batch-compatible** (methodology §7.1) and can be portion-balanced (meat-forward, ghee moderate, raita/curd accompaniment, salad). Occasional slots, not daily.

### 2.8 Hill / tribal millet belts (Yelagiri, Yercaud foothills, Shevaroys side)
Millet-and-greens cuisines (small-scale, foraged): ragi/jowar/samai staples, wild greens (pani saru?/keerai varieties), groundnut, millets-based porridges. **Value:** authentic low-cost high-fibre breakfast/snack rotation; Salem's Yercaud foothills grow belt makes these produce locally available [S57-adjacent, Salem mandi context].

## 3. Breakfast catalogue (TN focus)

| Dish | Base | Technique | Flavour/texture | Nutrition notes (est. → doc 3) |
|---|---|---|---|---|
| Idli | rice + urad dal (fermented ~2:1–3:1) | steam | soft-sour, sponge | low fat (~0 fat), fermented ↑Fe/Zn bioavailability [S21]; ~39 kcal/piece (small) per [S23, C-grade] |
| Dosa | same batter, thinner | tawa-griddle, 1–2 tsp oil/ghee | crisp-sour | ~120 kcal/plain dosa [S23, C]; oil is the variable |
| Uthappam | same batter, thick | tawa, topped (onion/chilli/tomato) | soft-cake | veg-topped adds micronutrients |
| Adai | mixed dals + rice (less/no fermentation) | tawa | earthy, protein-dense | **higher protein per piece than plain idli/dosa** (multi-dal) |
| Ven pongal / white pongal | rice + moong dal (Ven pongal); rice + urad + ghee + pepper-cumin (illuppai/kala pongal) | cook in ghee, temper | ghee-aroma, pepper warmth | ghee = finishing-fat model (methodology §4.3.4); pongal identity protected (§5.8) |
| Upma | semolina/rava or broken wheat | roast + cook with veg | savoury-grainy | rava = refined (lower fibre); broken wheat/ragi versions upgrade |
| Sakkarai pongal (festival) | rice + jaggery + ghee | ghee-cook, temper | sweet-ghee | festival slot; calorie-dense by design — occasional |
| Appam | rice batter + coconut (fermented) or immediate (neer appam?) | bowl-tawa, lace edge | soft-lace, sweet-sour | coastal breakfast |
| Puttu | rice flour + coconut, layered | steam in puttu kutti | moist-sweet-savoury | Kerala-TN border; coconut fat |
| Idiyappam (string hoppers) | rice flour dough | press + steam | delicate strands | low fat; pairs with stew/kala |
| Kanji + thogayar | rice porridge + spiced side | boil | soft-warm | hydration-first breakfast; light |
| Koozh / kumbu? | jowar/ragi/milk? porridge (Kongu) | churn-cook | thick-earthy | **millet breakfast — Kongu heritage**; high fibre |
| Pidi / kalakki? | rice flour dumplings in curry | boil | soft | regional |
| Thattu / kozhu | day-old idli/dosa batter spread | tawa-griddle | crisp-sour | **zero-waste breakfast** (methodology §6.3.5) |
| Poori (festival) | wheat dough | deep-fry | puff-crisp | occasional slot by design (fried food ≤1–2/week rule) |
| Ellu urundai / rice-sesame sweets | rice + sesame + jaggery | shape | sweet-nutty | winter/Kongu; calcium (sesame) + iron |
| Ragi mudade / malli | ragi flour + water/jaggery | steam-knead-beat | dense-earthy | **Salem/Kongu breakfast; calcium-dense millet** |
| Sambar sadam / left-over-sadam soak | leftover sambar + rice | soak-serve | sour-savoury | breakfast reuse pattern |

## 4. Lunch/dinner component catalogue (rotating pools)

**Sambar family:** toor-dal sambar (vegetable-rotating), arachuvitta sambar (Chettinad-style freshly ground), kadamba sambar (Kongu festival, seasonal veg), mor kuzhambu (buttermilk-yogurt, no dal — cooling), paruppu uzhunnu (urad+rice thickening), vathal kuzhambu (sun-dried vegetable), brinjal/ivy-gourd/pumpkin variants.
**Rasam family:** pepper-milli rasam, pisi paruppu rasam (pea-lentil), garlic (pungusi) rasam, tomatico (tomato) rasam, ellu rasam (sesame-ginger, Kongu winter), kollu rasam (horse gram — Kongu iron tradition), lemon rasam (cold-seasonal, no cooking).
**Kootu family:** beans-carrot kootu, vazhakkai (raw banana) kootu, thakkali kootu, pumpkin-kootu, ulundhu kali (Kongu rice-urad-fenugreek), sprouted-moong kootu (modern-TN, high-fibre upgrade).
**Poriyal family (one per meal):** beans, carrot, beetroot, cabbage, lauki/bottle gourd, snake gourd, brinjal, spinach/murungai greens, drumstick (muringa), banana stem (vazhakkai?), knol-khol; **variants:** coconut-grated (thoran-style), podi-coated (milagai podi poriyal — Chettinad), stir-fried with shallot-garlic (Kongu).
**Kuzhambu/curry mains (non-veg slots):** meen kuzhambu (coastal), mathi meen (sardine) fry/roast, nethili fry, chicken chettinad, nattu kozhi kozhambu (Kongu), egg roast/egg kurma, mutton curry (occasional), prawn moilee (coastal-Malayali crossover), fish fry (vetilai/ seer steaks), Chettinad-style chicken 65 (fried-occasional).
**Veg mains (rotation pool):** kizhangu varuval (potato), tomato thokku, kuzhambu variants — vathal kuzhambu (sun-dried veg), paruppu kuzhambu, mor kuzhambu, puli kuzhambu; the kootu + poriyal + kuzhambu triad covers the weekly veg pool.
**Accompaniments (fixed slots):** curd/mor, pickle (mango/lemon/carrot; nungu-palm varieties coastal), appalam/papad (roast variant for oil trim), podi (milagai/idli/ellu), thokku, onion-radish-cucumber salad, payasam (weekend/occasion).

## 5. Snacks & beverages

| Item | Notes |
|---|---|
| Sundal (boiled chickpeas/peas/groundnut) | **high-protein, high-fibre snack; cheap; Kongu/coastal both** |
| Murukku / mixture / untu podi | fried festival snacks — occasional slots |
| Vada (medu/paruppu) | steamed-fried; breakfast-festival |
| Potato fry / kizhangu roast with chilli | quick side; Kongu-style with shallots |
| Roasted groundnut (veruppundal) / boiled kadalai | cheap fat + protein snack |
| Sprouted salad (moong/kollu sprouts) | **iron/fibre upgrade snack; vitamin C pairing** |
| Filter coffee / kaapi | decoction + milk; TN ritual; antioxidants; sugar variable |
| Tea (nila tee) | **tannin–iron interaction: keep ≥45–60 min from meals** [S38, S39] |
| Majjiga / chaas / mor | buttermilk — hydration, calcium, probiotics, lactose-light [S32] |
| Panakam | jaggery-cumin-lemon drink — summer electrolyte (traditional ORS-like) |
| Nungu neer / tender coconut water | summer hydration-electrolyte |
| Ellu neer / ellu pani | sesame-ginger-jaggery — Kongu winter drink |
| Koozh | Kongu summer/winter porridge drink-food |
| Neera (palm sap) | seasonal coastal |
| Jigarthanda (Madurai), milk-jiggery specials | dessert-beverages — occasion |

## 6. Sweets & festivals (occasion slots, not daily)

Payasam (paruppu, rice-ada, paal), **ada pradhaman** (Kongu/Iyer jaggery-coconut), **opputtu** (rice-chickpea-jaggery-ghee sweet [S56]), sakkarai pongal (rice-jaggery-coconut — the archetypal Pongal-festival sweet), murukku, untu podi, mixture, laddu (ellu urundai — sesame-jaggery; kadalai urundai — peanut). **Jaggery (karupatti/kai karukay) carries trace minerals but is still sugar** — quantity discipline applies (doc 9). Festival calendar: Pongal (sarkara pongal, ellu items), Thai Pongal harvest, Tamil new year, Deepavali (murukku/untu podi), Ganesha Chaturthi (modakam-style rice sweets).

## 7. Other South Indian cuisines (rotation expansion pool — methodology §3.1)

### 7.1 Kerala
- **Signature:** appam + stews (coconut-milk, pepper-cardamom), puttu + kadala curry (chickpea — protein pairing), **sadhya** (banana-leaf 20+ dish format: kichadi, thoran, olan, avial, pickle, pappu, payasam — a masterclass in shared-menu composition), meen pollichathu, Thalassery chicken & Thalassery briyani, meen moilee, idiyappam + egg roast, kanji + ulli (ginger) thayir sadam.
- **Profile:** coconut (oil, milk, scraped) dominance; vinegar/coconut souring; pepper & curry leaf; rice + tapioca + ragi staples.
- **Adoption value:** puttu-kadala, appam-stew, thoran/olan slots; tapioca (sapest?/cassava) is cheap and Kongu-adjacent [Salem mandi lists tapioca ₹30–49/kg range seen Dec 2026 — seasonal produce].

### 7.2 Andhra Pradesh
- **Signature:** **pappu chaaru** (tamarind-dal broth — cousin of rasam/sambar), **pulihora** (tamarind rice), gutti vankaya (brinjal), gongura (sorrel leaves — iron-rich leaf + tang, signature), Dosas (set dosa, rava dosa), biryani (Hyderabadi crossover), natu kodi kura (country chicken curry).
- **Profile:** **chilli-forward heat** (Guntur chilli), tamarind, sesame/oil-heavy, fermented batters shared with TN, pickles (avakai?/allam-pachi — ginger pickles).
- **Adoption value:** pappu chaaru as a lunch-rotation sambar variant; **gongura (sorrel leaves)** — already on Salem mandi lists (retail ₹14–17/kg range, Dec 2026 data, doc 3) — as an iron-rich tangy side; set-dosa/rava-dosa formats; tamarind-rice formats.

### 7.3 Telangana
- **Signature:** Hyderabadi dum briyani (kacchi style), **sarva pinda** (mixed vegetable-dal one-pot curry), country-chicken (nattu kodi) preparations, **jonna rotte + bagara/pulusu rice** (jowar flatbread with dal-tempered rice), brinjal bagara (bagara baingan).
- **Profile:** jowar (jonna) flatbreads, rice+pappu one-pot culture, garlic-mirchi toning, dumb-cooked rice dishes.
- **Adoption value:** jonna rotti already in Kongu pool; bagara-rice format (dal-tempered rice) = easy weeknight one-pot; dumb briyani = weekend slot.

### 7.4 Karnataka
- **Signature:** **jolada rotti** (jowar flatbread — same family as jonna rotti), **bisi bele bath** (one-pot vegetable-dal dish, breakfast-lunch), the classic worker's plate **ragi mudde + soppu (greens) curry + neutral side**, dosa variants (Mangalorean, **neer dosa** — low-oil), **holige/poli** (whole-wheat-jaggery-coconut), **ulithe vade + saaru** (festival pair); idli-dosa shared with TN.
- **Profile:** **jowar & ragi dominance in northern Karnataka (matching Kongu)**, jaggery + coconut sweets, sambar/saaru shared with TN, ghee-heavy festival foods.
- **Adoption value:** bisi bele bath (one-pot, batch-friendly, fibre-rich), jolada rotti (== jonna rotti crossover), ragi-mudde meal format, neer dosa (low-oil format).

## 8. Flavour-profile map (six-taste framework per dish family — feeds methodology §4.1)

| Dish family | Sour | Sweet | Salty | Pungent | Astringent | Bitter | Aroma engine |
|---|---|---|---|---|---|---|---|
| Sambar | tamarind | jaggery-trace | salt | chilli+pepper | — | veg | sambar podi roast + mustard/curry leaf tempering |
| Rasam | tamarind/lemon | — | salt | pepper-garlic | — | — | roasted pepper, asafoetida, curry leaf |
| Kootu | tamarind?/tomato | coconut sweetness | salt | podi | coconut | — | coarse podi + coconut + mustard |
| Poriyal | lemon?/tomato (rare) | — | salt | chilli | vegetable | veg | mustard + urad dal + curry leaf + coconut |
| Chettinad masala | tamarind/tomato | — | salt | **black pepper dominant** | kalpasi depth | — | roasted whole spice + coconut + stone-grind |
| Kongu preparations | country tomato, tamarind | jaggery (sweets) | salt | dry ginger, garlic | kollu | — | copra, gingelly oil, roasted turmeric |
| Pongal/ven | — | none (white pongal is savoury; sweet pongal is a separate festival dish) | salt | pepper-cumin | — | — | **ghee-roast aroma** (identity attribute §5.8) |
| Curd rice | curd lactic | — | salt | ginger/green chilli | — | — | mustard + curry leaf + sesame oil tadka |

## 9. Seasonal availability & Salem context (feeds methodology §3.3 menu seasonality)

- Salem district growing belts (Mecheri, Omalur, Attur, Thalaivasal, Edappadi, Sankari, Yercaud foothills) supply tomato, small onion, brinjal, drumstick, gourds, tropical greens [Salem mandi context, retrieved Dec 2026]; district known for mango, tapioca, small onion production.
- **Seasonal rotation anchors:** summer — nungu neer, panakam, curd-heavy mor kuzhambu, ash gourd, bitter gourd, brinjal; monsoon (SW + NE) — gourds/ladies-finger/gluts stabilise (Salem mandi price-stabilisation pattern), mushroom, leafy greens flush; winter (Kongu) — ellu preparations, ragi, kollu rasam, leafy greens (murungai, keerai varieties), mango pickles in summer shoulder; mango season (summer) — aamras?/mango thokku, mango pickle-making season.
- Festival calendar slots: Pongal (sarkara pongal, ellu items), Thai Pongal harvest, Deepavali (fried snacks), Tamil new year.

## 10. Recipe-library onboarding notes (for Stage 1B/1C capture)

1. **Family recipes first** (methodology §3.2): capture the household's sambar/rasam/podi recipes verbatim — they are the taste baseline and identity-attribute source.
2. Each catalogue entry above becomes a canonical record (doc 3 provides the ingredient/nutrition seed fields).
3. Regional expansion ordering by fit: **Kongu (home region) → home-style TN → coastal small-fish → Chettinad (weekend) → Kerala/Andhra/Karnataka rotation slots → Tamil Muslim dum/weekend**.
4. Every dish gets: identity attributes (§5.8), six-taste profile (§8), prep class, storage/safety notes (doc 6), and a trial cook before taste scoring.