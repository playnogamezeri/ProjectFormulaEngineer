# MOTION4I — The Nexus

A growing, source-conscious entertainment encyclopedia for anime and television. The project organizes series, characters, episodes, creative personnel, story worlds and critical analysis into dedicated, interconnected reference pages.

**Live website:** https://playnogamezeri.github.io/ProjectFormulaEngineer/

## Worlds

### Anime World
The Anime World is a multi-universe encyclopedia covering series across action, adventure, supernatural fantasy, martial arts, science fiction and sports.

Current universe directory:
- Naruto
- Dragon Ball Z
- Bleach
- One Piece
- Hunter × Hunter
- Beelzebub
- Jujutsu Kaisen
- Fullmetal Alchemist: Brotherhood
- My Hero Academia
- Attack on Titan
- Hajime no Ippo
- The Prince of Tennis
- Haikyu!!
- Eyeshield 21
- History's Strongest Disciple Kenichi
- Yu Yu Hakusho
- The Seven Deadly Sins
- Chainsaw Man
- Toriko
- Fairy Tail
- Soul Eater
- Death Note
- Code Geass
- Demon Slayer: Kimetsu no Yaiba
- Vinland Saga
- Solo Leveling
- Gintama
- Rurouni Kenshin
- Berserk
- One-Punch Man

Individual universe pages connect to character dossiers and other reference material. Coverage is being expanded progressively; a listed universe or profile should not be assumed complete merely because its page exists.

### Television World
The Television World applies a format-aware encyclopedia structure to television programmes.

**Current model entry**
- [CBS Summer Playhouse (1987–1989)](https://playnogamezeri.github.io/ProjectFormulaEngineer/television/cbs-summer-playhouse.html) — anthology-series overview, broadcast and production profile, season history, episode guide, pilot catalogue, performers, pilot outcomes, themes, legacy and sources.

CBS Summer Playhouse is the template example for future television entries. The structure is designed to adapt to each programme's format: anthology, sitcom, drama, crime series, miniseries, variety programme or other television form. Episode and cast records should reflect the actual production format rather than forcing every show into the same model. The model page now also includes **Section 14 — Purpose & Moral of the Story**, an interpretive essay examining the programme's broader purpose, the ideas its format brings forward, and a possible moral reading. This section must be clearly identified as editorial interpretation—not an official statement of the network or creators—and adapted to each show's actual themes and format.

## Character and episode research

Character dossiers can include:
- Identity, background and life chronology
- Personality and psychological characterization
- Affiliations, relationships and narrative role
- Abilities, techniques, limitations and demonstrated feats
- Canon status, adaptation differences and continuity notes
- Individual character portrait artwork where available
- References and clearly identified research gaps

Television entries can include:
- Series identity, format and broadcast history
- Seasons and episode-by-episode catalogue
- Pilot concepts and development outcomes
- Cast, guest performers and creative personnel
- Performance reviews and character/role analysis
- Reception, legacy and source verification
- **Purpose & Moral of the Story:** an essay interpreting the programme's broader purpose, central ideas, and possible moral significance, grounded in its actual content and clearly distinguished from documented creator or network intent.

## Research standards

Information should be distinguished as **Canon / primary record**, **Secondary source**, **Interpretation**, **Fan theory**, or **Real-world comparison**, as appropriate.

- Cite sources for factual claims and identify what each source supports.
- Do not present an interpretation as an established fact.
- Preserve meaningful disagreements between databases and historical records; explain conflicts rather than silently choosing a total.
- Distinguish a pilot broadcast from a series order or full-season commission.
- Distinguish a guest appearance from a regular cast role.
- Keep adaptation-specific details separate when anime, manga, films or television versions differ.
- Mark unknown or unverified details as research gaps instead of inventing information.

## Design and implementation

- Static, responsive HTML/CSS pages hosted with GitHub Pages.
- Shared styling and reusable page structures where practical.
- Interconnected directories, section navigation and individual reference pages.
- Portrait assets stored in `assets/characters/Portraits/` and displayed on individual character dossiers; the anime character index is kept text-focused.
- No build step or backend is required for the current static site.

## Repository structure

- `index.html` — main MOTION4I website entry point.
- `universes/` — Anime World universe encyclopedias and related pages.
- `universes/characters/` — individual anime character dossiers.
- `television/` — Television World programme encyclopedias.
- `assets/characters/Portraits/` — individual character portrait assets.

## Development approach

Work is delivered in verifiable increments. A page, image or section is considered complete only after its repository file exists, its links and asset paths are checked, and the live deployment is allowed to update. Directory counts and coverage claims should reflect the current repository rather than planned work.

## Local use

Open `index.html` in a modern browser. The current site is primarily static and can be browsed without a backend or paid service.

## Archive

The previous Formula of Everything engineering site is preserved in Git branch `archive/formula-engineer-2026-11-15`.

## Character portrait coverage

Run `python3 scripts/character_portraits.py --csv portrait-audit.csv` to list portrait coverage across anime, film, and television profiles. Without `--apply`, it only audits the pages. The report counts pages, not distinct characters; several series have both a short profile and a longer dossier.

Use `--apply` to add portraits from existing repository artwork where the series and character match. It leaves existing portraits in place and does not guess on ambiguous or missing artwork. Review any new asset's character, source, and reuse rights before adding it to this repository.

### Generated fan illustrations

When reusable artwork is unavailable, approved illustrations can be stored under `assets/characters/fan-illustrations/<series>/`. Register their relative paths in `assets/characters/generated-portraits.json` under a `collection/title-slug` group such as `anime/bleach`, `film/avengers-endgame`, or `television/friends`, and then the exact profile slug. Older anime-only group names (such as `bleach`) still work, but do not list the same profile in both formats. Map alternate profile slugs to the same image only after confirming they depict the same character. The script labels these images as **AI-generated fan illustrations**, not official artwork. Existing verified images take priority, and no third-party image needs to load when opening a profile.

For the first Bleach set, the [official character guide](https://bleach-anime.com/en/character/) served as an identity reference; its artwork was not copied into this repository.

The December 6 set used the original publishers or studios as identity references only. The images attached to profiles are newly generated fan illustrations, not copied promotional stills:

- Anime: [Jujutsu Kaisen](https://jujutsukaisen.jp/character/), [Demon Slayer](https://demonslayer-anime.com/infinitycastle/character/), [Chainsaw Man](https://www.chainsawman.dog/tvseries/character/) and [Reze Arc](https://chainsawman.dog/movie_reze/), [One Piece](https://one-piece.com/character/).
- Film: [Avatar (2009)](https://www.avatar.com/movies/avatar/), [Dawn of the Planet of the Apes (2014)](https://www.20thcenturystudios.com/movies/dawn-of-the-planet-of-the-apes).
- Television: [Breaking Bad](https://www.sonypictures.com/tv/breakingbad).

For a reviewed contact sheet, `python3 scripts/install_portrait_sheet.py SHEET COLLECTION/TITLE ROWSxCOLS SLUG...` (requires Pillow) splits equal tiles into individual WebPs and registers exact missing profile slugs in row order. Use `-` to skip a tile. Review the sheet for correct identities, order, and crop before registering; the script checks paths and coverage, not who is pictured.

### December 7 portrait sources

The Akame ga Kill! and Berserk profile crops reuse artwork already displayed in the MOTION4I repository. The exact portrait, original roster asset, and crop bounds are recorded in `assets/characters/reused-roster-portraits.json`. Alternate dossiers share the crop only when the named identity and form match. The [Akame ga Kill! character guide](https://akame.tv/character.html) and [Berserk Memorial Edition character guide](https://berserk-me.com/character/) were identity references only; no imagery from those sites was copied.

The [Paramount cast guide for Interstellar](https://www.paramountpictures.com/movies/interstellar) and [AFI Catalog entry](https://catalog.afi.com/Film/70145-INTERSTELLAR) served as identity references for new, labeled fan illustrations. No production stills were reused.

The [Peacock guide for Brooklyn Nine-Nine](https://www.peacocktv.com/stream-tv/brooklyn-nine-nine) served as the cast and identity reference for six new, labeled fan illustrations. No promotional photography was copied.

### December 8 portrait sources

Four alternate dossiers for Attack on Titan and Beelzebub now use the same existing local character portraits as their matching profiles. Each alias is restricted to the exact anime series and dossier slug.

The [official Fullmetal Alchemist: Brotherhood character guide](https://fullmetalalchemistusa.com/character/), [TV Tokyo's Fairy Tail character guide](https://www.tv-tokyo.co.jp/anime/fairytail2015/chara/), and the [Television Academy’s The Wire entry](https://www.televisionacademy.com/shows/wire) were used to check character identities. New images are labeled fan illustrations, not studio artwork.

[Warner Bros.’ Inception film page](https://www.warnerbros.com/movies/inception) was the film reference for the newly illustrated Inception profiles. No production stills were reused.

The [20th Century Studios film guide](https://www.20thcenturystudios.com/movies/rise-of-the-planet-of-the-apes) served as the Rise of the Planet of the Apes reference. Portraits are new fan illustrations for the 2011 film rather than images reused from the later films.

### December 9 portrait sources

Newly illustrated profiles use labeled, original fan art. The source guides below were consulted for identity and continuity only; the draft does not include official stills from them.

- [My Hero Academia character guide](https://heroaca.com/character/)
- [Solo Leveling anime character guide](https://sololeveling-anime.net/character/)
- [Friends series guide](https://www.tbs.com/shows/friends)
- [Warner Bros. Gran Torino film page](https://www.warnerbros.com/movies/gran-torino)
- [Amblin’s Cast Away film page](https://amblin.com/movie/cast-away/)
- [Berserk Memorial Edition character guide](https://berserk-me.com/character/)
- [NARUTO's official Boruto guide](https://naruto-official.com/en/special/tbv)

The Boruto batch depicts the Boruto era instead of reusing younger Naruto-era character portraits. The Berserk batch depicts Femto in his transformed form, separate from Griffith's existing human portrait.

### December 10 portrait sources

The [VIZ Hunter × Hunter series guide](https://www.viz.com/hunter-x-hunter) and [Sunrise's Inuyasha production guide](https://www.sunrise-inc.co.jp/international/work/detail.php?cid=29) were used for character and continuity reference. The new profile art is original AI-generated fan illustration, not copied studio art.

### December 11 portrait sources

The [official One-Punch Man character directory](https://onepunchman-anime.net/character/) and [Crunchyroll's HAIKYU!! series guide](https://www.crunchyroll.com/series/GY8VM8MWY) were used to check character identities and continuity. The new images are original, labeled fan illustrations; publisher art was not copied. The combined Lord Boros / “God” dossier was left without a portrait because the reviewed illustration depicts only Boros.

### December 12 portrait sources

These guides were used to check the characters and their versions. The new portraits are labeled, original AI-generated fan illustrations; the draft does not copy production stills or cosplay photos. Fate/Zero and Fate/stay night use separate illustrations for their respective appearances.

- [Official Mob Psycho 100 character guide](https://mobpsycho100.com/character/) and [second-season character guide](https://mobpsycho100.com/2nd/chara/reigen.html)
- [Aniplex’s Fate/stay night: Unlimited Blade Works character guide](https://www.fatestaynightusa.com/ubw/chara/) and [Heaven’s Feel character guide](https://www.fatestaynightusa.com/1st/story-chara/chara.html)
- [Aniplex’s Fate/Zero production listing](https://www.aniplex.co.jp/lineup/fate-zero/) and [Aniplex USA cast guide](https://aniplexusa.com/pdf/PR_0704_FateZero.pdf#page=4)
- [Sony Pictures Classics’ Crouching Tiger, Hidden Dragon film guide](https://www.sonyclassics.com/film/crouchingtigerhiddendragon/) and [AFI cast listing](https://catalog.afi.com/Film/61115-CROUCHING-TIGER-HIDDEN-DRAGON?cxt=filmography)
- [Netflix’s The Queen’s Gambit series guide](https://www.netflix.com/tudum/the-queens-gambit-limited-series)
- [Netflix’s Cobra Kai cast and character guide](https://www.netflix.com/tudum/articles/a-guide-to-cobra-kai)

### December 13 portrait sources

The following studio, distributor, and cast guides were checked for character identity and continuity. The new artwork is labeled AI-generated fan illustration; no publisher stills, actor event photos, or cosplay photography were copied.

- [Crunchyroll’s Yu Yu Hakusho anime guide](https://www.crunchyroll.com/series/GR9PKENW6/yu-yu-hakusho) and [Aniplex’s Magi character guide](https://www.magi-usa.com/character/)
- AFI cast records for [The Return of the King](https://catalog.afi.com/Catalog/moviedetails/54279) and [The Two Towers](https://catalog.afi.com/Catalog/MovieDetails/53999)
- [Warner Bros.’ The Departed listing and cast via Apple TV](https://tv.apple.com/us/movie-bundle/award-winning-contemporary-best-picture-collection/umc.cmr.its.bun.1amhtvcnpqywilcep8p8vlff3)
- [Peacock’s Parks and Recreation series and cast guide](https://www.peacocktv.com/stream-tv/parks-and-recreation)

Four Two Towers profiles deliberately share their newly illustrated Return of the King portraits: Frodo and Sam in their continuing travel costumes, Gandalf as Gandalf the White, and Gollum in the same film-trilogy form. The Two Towers’ other entries were not inferred from names alone. The Parks and Recreation combined dossier shows both April Ludgate and Andy Dwyer in its portrait.

### December 14 portrait sources

These distributor, publisher, and studio guides were used to check character identity and continuity. The portraits added in this batch are labeled AI-generated fan illustrations, not copied official art or photographs. The two shared Soul Eater profiles each show both listed characters.

- [Crunchyroll’s Soul Eater series guide](https://www.crunchyroll.com/series/GYX0ZW80R/soul-eater) and [Yen Press’s Soul Eater manga catalog](https://yenpress.com/series/soul-eater)
- [Official Re:ZERO anime character guide](https://re-zero-anime.jp/tv/character/)
- [Production I.G’s Kuroko’s Basketball production listing](https://production-ig.co.jp/works/kurobas/)
- [20th Century Studios’ I, Robot film guide](https://www.20thcenturystudios.com/movies/i-robot) and [the film’s cast listing](https://tv.apple.com/us/movie/i-robot/umc.cmc.5mffp3n83az89t42qnhew9vn5)
- [Hulu’s Futurama character guide](https://www.hulu.com/guides/futurama)

### December 15 portrait sources

- [Official Durarara!!×2 character directory](https://www.durarara.com/character/) and [Aniplex of America's version](https://www.durarara2usa.com/character/)
- [Aniplex's Gurren Lagann production and cast guide](https://www.aniplex.co.jp/lineup/gurren/)
- [Official Vinland Saga anime character directory](https://vinlandsaga.jp/character/)
- [AFI catalog for The Fellowship of the Ring](https://catalog.afi.com/Catalog/MovieDetails/53926)

The anime portraits are newly posed, labeled AI-generated fan illustrations. No publisher frames or cosplay photographs were copied. The Fellowship of the Ring profiles for Frodo and Sam reuse the earlier fan illustrations in their late-Fellowship traveling outfits, which carry across the trilogy. The crowned Return of the King portrait of Aragorn is not reused for his earlier Ranger profile.

### December 16 portrait sources

These references were used to verify character identity and continuity. The profile art is newly posed, labeled AI-generated fan illustration; no publisher stills or cosplay photographs were copied.

- [Official Rurouni Kenshin USA character guide](https://rurounikenshin-anime.com/character/)
- [FlyingDog’s Samurai Champloo series listing](https://www.jvcmusic.co.jp/flyingdog/-/Animedata/Z0793.html) and [Crunchyroll’s series feature](https://www.crunchyroll.com/news/features/2024/7/21/late-to-the-party-samurai-champloo)
- [MBS’s official K: Return of Kings site](https://www.mbs.jp/k-project/)

### December 17 portrait sources

The Dragon Ball Z dossier for Son Goku (Kakarot) now uses the repository's existing Goku character illustration. The Two Towers dossier for Théoden reuses the trilogy's earlier fan portrait of the restored King of Rohan in his horse-emblazoned helmet, checked against the [Royal Armouries' production helmet reference](https://shop.royalarmouries.org/collections/helmets/products/lord-of-the-rings-helm-of-king-theoden).

The ten Slam Dunk portraits are labeled, newly posed AI fan illustrations. The [official game roster](https://global.slamdunkmobile.com/) and [Toei Animation's film guide](https://www.toei-animation.com/catalog/the-first-slam-dunk/) were identity references; publisher frames were not copied.

The six Peaky Blinders portraits are labeled, newly posed AI fan illustrations checked against [Netflix Tudum's cast guide](https://www.netflix.com/tudum/articles/peaky-blinders-season-6-cast-guide). Production stills were not copied.

### December 18 portrait sources

- [Crunchyroll's 1998 Trigun episode and character listing](https://www.crunchyroll.com/watch/G6KE51016/murder-machine). The six reviewed portraits follow the classic anime designs, not the later reboot. Manga-only and ambiguous dossiers remain untouched.
- [VIZ's Eyeshield 21 series and volume guides](https://www.viz.com/eyeshield-21). The ten portraits use the corresponding school and team identities, including the early Teikoku number 21 depiction for Yamato.
- [Hulu's How I Met Your Mother cast guide](https://www.hulu.com/guides/how-i-met-your-mother). The complete six-profile site roster uses newly posed fan portraits, not cast stills.
- [Paramount's School of Rock film and cast guide](https://www.paramountmovies.com/movies/school-of-rock). The eight portraits depict the 2003 film, not the later stage or television adaptations.

All December 18 portraits are labeled AI-generated fan illustrations. Reference materials were not copied into the site.

### Portrait batch: Dragon Ball Z, Gintama, Catch Me If You Can, and The Fresh Prince of Bel-Air

The 28 portraits in this batch are AI-generated, unofficial fan illustrations. The [Dragon Ball Official Site](https://en.dragon-ball-official.com/news/01_3864.html), [Shōnen Jump's Gintama guide](https://www.shonenjump.com/j/rensai/gintama/), [Paramount cast listing](https://www.paramountmovies.com/movies/catch-me-if-you-can), and [Warner Bros. Discovery's original cast reunion release](https://press.wbd.com/us/media-release/hbo-max/will-smith-shares-first-trailer-fresh-prince-reunion-special-hbo-max) are identity references, not artwork sources.

### Portrait batch: Food Wars! and Shaman King

These 20 newly posed, unofficial AI-generated fan illustrations were checked against the roster identities. [VIZ's Food Wars! catalog](https://www.viz.com/food-wars) and [Kodansha's Shaman King guide](https://kodansha.us/series/shaman-king/) were used as identity references, not as portrait artwork sources.

### Portrait batch: D.Gray-man, The Prince of Tennis, Your Lie in April, 21 Jump Street, Mean Girls, Friday Night Lights, and Prison Break

These 52 newly posed, unofficial AI-generated fan illustrations use the following sources to check character identities and continuity, not as portrait artwork sources: the [D.Gray-man anime character guide](https://dgrayman-anime.com/character/character.html), the [official Prince of Tennis character guide](https://tenipuri.jp/character/rikkai), [A-1 Pictures' Your Lie in April project page](https://a1p.jp/works/kimiuso/), [Sony Pictures' 21 Jump Street page](https://www.sonypictures.com/movies/21jumpstreet), [Paramount's Mean Girls (2004) page](https://www.paramount.com/movies/mean-girls), [Paramount+'s Friday Night Lights series guide](https://www.paramountplus.com/sneak-peak/where-to-watch-friday-night-lights/), and [Netflix Tudum's Prison Break series guide](https://www.netflix.com/tudum/articles/prison-break-release-date-news).

### Portrait batch: Akame ga Kill!, Hajime no Ippo, The Dark Knight Rises, Black Swan, and It's Always Sunny in Philadelphia

These are newly posed, labeled AI-generated fan illustrations. The [Akame ga Kill! character guide](https://akame.tv/character.html), [Nippon TV's Hajime no Ippo guide](https://www.ntv.co.jp/english/pc/2011/03/hajime-no-ippo-the-fighting.html), [DC's The Dark Knight Rises film guide](https://www.dc.com/movies/the-dark-knight-rises-2012), [Searchlight's Black Swan film guide](https://www.searchlightpictures.com/blackswan/), and [FX's Sunny cast guide](https://www.fxnetworks.com/shows/its-always-sunny-in-philadelphia/cast) were consulted as identity and continuity references, not as artwork sources.

### Portrait batch: Tokyo Ghoul, Hitman Reborn!, Fast Five, 2 Fast 2 Furious, (500) Days of Summer, and Arrested Development

All additions are newly posed, labeled AI-generated fan illustrations. The sources below were consulted for identity and continuity, not copied as portrait artwork.

- [Marvelous' Tokyo Ghoul:re guide](https://www.marv.jp/special/tokyoghoul/chara.html) and [Crunchyroll's Tokyo Ghoul series page](https://www.crunchyroll.com/series/G6NV7Z50Y/tokyo-ghoul)
- [the Reborn! anime character guide](https://www.marv.jp/special/reborn/character/index.html) and [official anniversary roster](https://khreborn-anime.jp/news/30/)
- [Universal's Fast Five guide](https://www.universalpicturesathome.com/movies/fast-five)
- [Netflix's Arrested Development cast announcement](https://about.netflix.com/en/news/the-bluths-are-back-again)
- [Searchlight's (500) Days of Summer guide](https://www.searchlightpictures.com/500daysofsummer/) and [the AFI catalog](https://catalog.afi.com/Film/67259-%28500%29-DAYS-OF-SUMMER)

- [Universal's 2 Fast 2 Furious entry](https://www.universalpicturesathome.com/movies/fast-furious-collection-1-2)

### Portrait batch: The Seven Deadly Sins, Noblesse, Coach Carter, Forgetting Sarah Marshall, House of Cards, and The Big Bang Theory

These are newly posed, labeled AI-generated fan illustrations. The source pages below were used as identity and continuity references, not as artwork sources.

- [The Seven Deadly Sins official character guide](https://2nd.7-taizai.net/character/)
- [Noblesse anime cast](https://noblesse-anime.com/caststaff/) and [the source WEBTOON](https://www.webtoons.com/en/action/noblesse/list?title_no=87)
- [Paramount's Coach Carter guide](https://www.paramount.com/movies/coach-carter)
- [Netflix's House of Cards guide](https://www.netflix.com/title/70178217)
- [The Big Bang Theory official cast overview](https://www.youtube.com/watch?v=uYoEv_lI6Xw)
- [Universal's Forgetting Sarah Marshall film guide](https://www.universalpicturesathome.com/movies/forgetting-sarah-marshall)

### Portrait batch: Vampire Knight, Trigun, Elf, Glee, and Ozark

These 34 portraits are labeled, unofficial AI-generated fan illustrations. The sources below are identity and continuity references; no clips, photos, or production stills were copied into the site. The four new Trigun dossiers specifically depict the Trigun Maximum continuity noted on those pages; the previously illustrated 1998 anime dossiers are unchanged. Ozark's combined profile depicts both Byrde siblings.

- [TV Tokyo's Vampire Knight guide](https://www.tv-tokyo.co.jp/contents/vampire-knight/chara/index.html), [Vampire Knight Guilty](https://www.tv-tokyo.co.jp/contents/vampire-knight2/chara/index.html), and [VIZ's Vampire Knight volume 17](https://www.viz.com/manga-books/manga/vampire-knight-volume-17/product/3038/digital)
- [Dark Horse's Trigun Maximum editions](https://prhcomics.com/book/?isbn=9781506738727) and [related volume](https://prhcomics.com/book/?isbn=9781506738765)
- [Warner Bros.' Elf trailer](https://www.youtube.com/watch?v=14o38xfHlXc)
- [Disney+'s Glee listing](https://www.disneyplus.com/browse/entity-4d0efcb0-960f-426b-9b38-2ff50ae4c9ab)
- [Netflix's Ozark guide](https://www.netflix.com/tudum/articles/ozark-season-4-preview-spoilers) and [Byrde siblings cast interview](https://www.netflix.com/tudum/articles/an-interview-with-ozark-kids-sofia-hublitz-and-skylar-gaertner)
