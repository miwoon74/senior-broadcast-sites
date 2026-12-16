"""2026-12-16 사이트 음반 광고·듣기 페이지 (사용자: "운영 중인 사이트 광고 칸에 음반 광고, 관심 있으면 와서 듣고 수익으로")

- 앨범 하나 = content/music/<앨범 id>.json + static/music/<앨범 id>.jpg (표지)
- 사이트마다 광고할 가수: sites.json 사이트의 music_lines (AKI·CLARA·BLT·PPONG)
- 발매 3일 전부터 '발매 예정' 배너·페이지, 발매일(한국 시간)부터 '지금 듣기', 발매 14일 뒤 배너는 다음 앨범으로(페이지는 남음)
- 듣기 페이지 플레이어 = 유튜브 Topic 곡 영상(디토 → 유튜브 뮤직, 재생이 음원 수익으로 정산) + 음악 앱 버튼 + 뮤직비디오
- 곡 영상 id·음악 앱 주소는 발매 뒤 노예2 tools\\music_links.py 가 채움(AI 없음)
"""
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

KST = timezone(timedelta(hours=9))
SHOW_BEFORE = 3     # 발매 며칠 전부터 보이나
BANNER_DAYS = 14    # 발매 뒤 며칠 동안 배너에 띄우나

# 음악 앱 버튼 = 디토 스마트링크(ditto.fm/…) 하나: 발매 전에는 '미리 저장'(Spotify·Apple·YouTube Music·Amazon·Deezer·TIDAL),
# 발매 뒤에는 각 앱으로 바로 가는 페이지. 디토가 무료로 만들어 줌(디토 앨범 화면 'Get Your SmartLink', 클릭 통계도 디토에서).
STORES = [("spotify", "Spotify"), ("apple_music", "Apple Music"), ("youtube_music", "YouTube Music"),
          ("amazon_music", "Amazon Music"), ("line_music", "LINE MUSIC"), ("deezer", "Deezer"), ("tidal", "TIDAL")]

LABELS = {
    "ko": {"go": "음악 앱에서 듣기", "presave": "발매 알림 받기 (미리 저장)", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "음악", "new": "새 앨범", "soon": "발매 예정", "out": "지금 듣기", "release": "발매일",
           "tracks": "수록곡", "listen_on": "음악 앱에서 듣기", "mv": "뮤직비디오", "play": "재생",
           "wait": "발매일부터 이곳에서 바로 들을 수 있어요.", "wait_links": "음악 앱 연결을 준비하고 있어요. 곧 이곳에 나타납니다.",
           "all": "모든 앨범", "more": "모든 음악 앱", "by": "SNB Radio 음악", "d_before": "{n}일 뒤 발매",
           "intro": "SNB Radio가 만든 음악입니다. 앨범마다 계절과 이야기가 있어요."},
    "ja": {"go": "音楽アプリで聴く", "presave": "発売前に保存する（Pre-save）", "apps": "Spotify・YouTube Music・Amazon Music・Deezer・TIDAL", "section": "音楽", "new": "ニューアルバム", "soon": "発売予定", "out": "いますぐ聴く", "release": "発売日",
           "tracks": "収録曲", "listen_on": "音楽アプリで聴く", "mv": "ミュージックビデオ", "play": "再生",
           "wait": "発売日からここですぐに聴けます。", "wait_links": "音楽アプリへのリンクを準備しています。まもなくここに表示されます。",
           "all": "すべてのアルバム", "more": "すべての音楽アプリ", "by": "SNB Radio ミュージック", "d_before": "あと{n}日で発売",
           "intro": "SNB Radioが届ける音楽です。アルバムごとに季節と物語があります。"},
    "en": {"go": "Listen on your music app", "presave": "Pre-save before release", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "Music", "new": "New album", "soon": "Coming soon", "out": "Listen now", "release": "Release date",
           "tracks": "Tracks", "listen_on": "Listen on your music app", "mv": "Music video", "play": "Play",
           "wait": "You can listen right here from the release date.", "wait_links": "Music app links are on the way and will appear here soon.",
           "all": "All albums", "more": "All music apps", "by": "Music from SNB Radio", "d_before": "Out in {n} days",
           "intro": "Music made by SNB Radio. Every album tells a seasonal story."},
    "zh-CN": {"go": "在音乐应用中收听", "presave": "发行前预存", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "音乐", "new": "新专辑", "soon": "即将发行", "out": "立即收听", "release": "发行日期",
              "tracks": "曲目", "listen_on": "在音乐应用中收听", "mv": "音乐视频", "play": "播放",
              "wait": "发行当天起即可在这里收听。", "wait_links": "音乐应用链接正在准备中，很快就会出现在这里。",
              "all": "全部专辑", "more": "全部音乐应用", "by": "SNB Radio 音乐", "d_before": "{n}天后发行",
              "intro": "SNB Radio 制作的音乐。每张专辑都有一个季节和一段故事。"},
    "zh-TW": {"go": "在音樂應用程式收聽", "presave": "發行前預存", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "音樂", "new": "新專輯", "soon": "即將發行", "out": "立即收聽", "release": "發行日期",
              "tracks": "曲目", "listen_on": "在音樂應用程式收聽", "mv": "音樂影片", "play": "播放",
              "wait": "發行當天起即可在這裡收聽。", "wait_links": "音樂應用程式連結準備中，很快就會出現在這裡。",
              "all": "全部專輯", "more": "全部音樂應用程式", "by": "SNB Radio 音樂", "d_before": "{n}天後發行",
              "intro": "SNB Radio 製作的音樂。每張專輯都有一個季節與一段故事。"},
    "es": {"go": "Escuchar en tu app de música", "presave": "Guardar antes del lanzamiento", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "Música", "new": "Nuevo álbum", "soon": "Próximamente", "out": "Escuchar ahora", "release": "Fecha de lanzamiento",
           "tracks": "Canciones", "listen_on": "Escuchar en tu app de música", "mv": "Videoclip", "play": "Reproducir",
           "wait": "Podrás escucharlo aquí desde el día del lanzamiento.", "wait_links": "Los enlaces a las apps de música aparecerán aquí muy pronto.",
           "all": "Todos los álbumes", "more": "Todas las apps de música", "by": "Música de SNB Radio", "d_before": "Sale en {n} días",
           "intro": "Música creada por SNB Radio. Cada álbum cuenta una historia de su estación."},
    "fr": {"go": "Écouter sur votre appli musicale", "presave": "Pré-enregistrer avant la sortie", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "Musique", "new": "Nouvel album", "soon": "Bientôt disponible", "out": "Écouter maintenant", "release": "Date de sortie",
           "tracks": "Titres", "listen_on": "Écouter sur votre appli musicale", "mv": "Clip", "play": "Lire",
           "wait": "Vous pourrez l'écouter ici dès le jour de sortie.", "wait_links": "Les liens vers les applis musicales arrivent bientôt ici.",
           "all": "Tous les albums", "more": "Toutes les applis musicales", "by": "Musique de SNB Radio", "d_before": "Sortie dans {n} jours",
           "intro": "Une musique créée par SNB Radio. Chaque album raconte l'histoire d'une saison."},
    "de": {"go": "In deiner Musik-App hören", "presave": "Vor dem Erscheinen speichern", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "Musik", "new": "Neues Album", "soon": "Erscheint bald", "out": "Jetzt anhören", "release": "Erscheinungstag",
           "tracks": "Titel", "listen_on": "In deiner Musik-App hören", "mv": "Musikvideo", "play": "Abspielen",
           "wait": "Ab dem Erscheinungstag kannst du es hier direkt hören.", "wait_links": "Die Links zu den Musik-Apps erscheinen hier in Kürze.",
           "all": "Alle Alben", "more": "Alle Musik-Apps", "by": "Musik von SNB Radio", "d_before": "Erscheint in {n} Tagen",
           "intro": "Musik von SNB Radio. Jedes Album erzählt eine Geschichte seiner Jahreszeit."},
    "ru": {"go": "Слушать в музыкальном приложении", "presave": "Сохранить до выхода", "apps": "Spotify · YouTube Music · Amazon Music · Deezer · TIDAL", "section": "Музыка", "new": "Новый альбом", "soon": "Скоро выйдет", "out": "Слушать сейчас", "release": "Дата выхода",
           "tracks": "Треки", "listen_on": "Слушать в музыкальном приложении", "mv": "Клип", "play": "Слушать",
           "wait": "Слушать здесь можно будет со дня выхода.", "wait_links": "Ссылки на музыкальные приложения скоро появятся здесь.",
           "all": "Все альбомы", "more": "Все музыкальные приложения", "by": "Музыка SNB Radio", "d_before": "Выйдет через {n} дн.",
           "intro": "Музыка от SNB Radio. Каждый альбом рассказывает историю своего сезона."},
}


def labels(lang):
    return LABELS.get(lang) or LABELS.get(lang[:2]) or LABELS["en"]


def today_kst():
    return datetime.now(KST).date()


def load(content_dir):
    """content/music/*.json → 앨범 목록(발매일 최신순)"""
    out = []
    for p in sorted(Path(content_dir, "music").glob("*.json")):
        try:
            a = json.loads(p.read_text(encoding="utf-8"))
        except Exception as e:      # 한 파일이 깨져도 사이트 전체는 만들어지게
            print(f"  ! 음악 파일 읽기 실패 {p.name}: {e}")
            continue
        a["release_d"] = date.fromisoformat(a["release"])
        a["slug"] = a["id"].lower().replace("_", "-")
        out.append(a)
    out.sort(key=lambda a: a["release_d"], reverse=True)
    return out


def for_site(albums, site, today=None):
    """이 사이트에 보일 앨범과 배너 하나"""
    lines = site.get("music_lines") or []
    if not lines:
        return [], None
    today = today or today_kst()
    lang = site["lang"]
    vis = []
    for a in albums:
        if a.get("line") not in lines or today < a["release_d"] - timedelta(days=SHOW_BEFORE):
            continue
        x = dict(a)
        x["out"] = today >= a["release_d"]
        x["days_left"] = (a["release_d"] - today).days
        x["story_t"] = (a.get("story") or {}).get(lang) or (a.get("story") or {}).get(lang[:2]) or (a.get("story") or {}).get("en", "")
        x["artist_t"] = (a.get("artist_names") or {}).get(lang) or (a.get("artist_names") or {}).get(lang[:2]) or a["artist"]
        x["stores"] = [(k, n, a.get("links", {}).get(k)) for k, n in STORES if a.get("links", {}).get(k)]
        x["smartlink"] = a.get("links", {}).get("smartlink", "")
        x["has_player"] = any(t.get("yt") for t in a.get("tracks", []))
        mv = a.get("mv") or {}
        x["mv_on"] = bool(mv.get("yt")) and (not mv.get("from") or datetime.fromisoformat(mv["from"]) <= datetime.now(KST))
        x["path"] = f"{site['base']}/music/{a['slug']}.html"
        x["cover_src"] = f"music/{a['id']}.jpg"
        vis.append(x)
    # 배너: 발매 14일 안의 가장 최근 발매 → 없으면 곧 나올 앨범(가장 가까운 날)
    recent = [x for x in vis if x["out"] and (today - x["release_d"]).days < BANNER_DAYS]
    soon = sorted([x for x in vis if not x["out"]], key=lambda x: x["release_d"])
    banner = recent[0] if recent else (soon[0] if soon else None)
    return vis, banner


def json_ld(x, abs_url):
    """구글·AI 검색용 MusicAlbum 구조화 데이터"""
    return {"@context": "https://schema.org", "@type": "MusicAlbum", "name": x["title"], "url": abs_url,
            "byArtist": {"@type": "MusicGroup", "name": x["artist"]}, "datePublished": x["release"],
            "genre": x.get("genre"), "numTracks": len(x.get("tracks", [])),
            "track": [{"@type": "MusicRecording", "position": i + 1, "name": t["title"]} for i, t in enumerate(x.get("tracks", []))],
            "sameAs": [u for _, _, u in x["stores"]] + ([x["smartlink"]] if x["smartlink"] else []) or None}
