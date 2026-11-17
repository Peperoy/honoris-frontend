#!/usr/bin/env python3
"""Download and optimize official brand collection images."""
from __future__ import annotations

import re
import ssl
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRANDS_DIR = ROOT / "public" / "images" / "brands"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

BRAND_SOURCES: dict[str, dict[str, str]] = {
    "roberto-collina": {
        "hero": "https://www.robertocollina.com/cdn/shop/files/Collina_SS26_19.jpg?v=1778071060&width=1920",
        "aesthetic1": "https://www.robertocollina.com/cdn/shop/collections/donna.jpg?v=1778072525&width=1200",
        "aesthetic2": "https://www.robertocollina.com/cdn/shop/files/261FXA34001-03_8.jpg?v=1772792841&width=1200",
    },
    "blonde-8": {
        "hero": "https://www.blondeno8.com/cdn/shop/files/01_2026_blonde_36459.jpg?width=2400",
        "aesthetic1": "https://www.blondeno8.com/cdn/shop/files/Aspen316_5200_modelfront.jpg?width=2400",
        "aesthetic2": "https://www.blondeno8.com/cdn/shop/files/01_2026_blonde_36893.jpg?width=2400",
    },
    "rrd": {
        "hero": "https://robertoriccidesigns.com/wp-content/uploads/2026/07/Clothing_01.jpg",
        "aesthetic1": "https://robertoriccidesigns.com/wp-content/uploads/2026/07/Watersports_01.jpg",
        "aesthetic2": "https://robertoriccidesigns.com/wp-content/uploads/2026/01/SplitPage_Sx_01_ok.jpg",
    },
    "philippe-model": {
        "hero": "https://a.storyblok.com/f/252529/1898x1978/4f6a576932/nuovo-progetto-2026-04-22t105421-659.jpg/m/1920x0/filters:quality(80)",
        "aesthetic1": "https://a.storyblok.com/f/252529/970x1017/b8bffddf4d/nuovo-progetto-2026-04-21t175027-180.jpg/m/1920x0/filters:quality(80)",
        "aesthetic2": "https://a.storyblok.com/f/252529/789x1494/f7cb0aa861/nuovo-progetto-2026-04-22t105959-426.jpg/m/1920x0/filters:quality(80)",
    },
    "ibeliv": {
        "hero": "https://www.ibeliv.fr/cdn/shop/files/2603-IBELIV-Ve_ronikaL-1698_1.jpg?v=1775657893&width=1920",
        "aesthetic1": "https://www.ibeliv.fr/cdn/shop/files/2603-IBELIV-Ve_ronikaL-0894.jpg?v=1775657893&width=1200",
        "aesthetic2": "https://www.ibeliv.fr/cdn/shop/files/2603-IBELIV-Ve_ronikaL-2012_1_1.jpg?v=1775658459&width=1200",
    },
    "bella-dahl": {
        "hero": "https://www.belladahl.com/cdn/shop/files/031226_BD_su_parker31456_copy.jpg?v=1778021543&width=1920",
        "aesthetic1": "https://www.belladahl.com/cdn/shop/files/012325_BD_SP2626331_4608a4b9-40d2-4f85-b88a-da00f1c2a3b8.jpg?v=1775504090&width=1920",
        "aesthetic2": "https://www.belladahl.com/cdn/shop/files/split-back-button-down-white-7378073.jpg?v=1777484989&width=1200",
    },
    "montagut": {
        "hero": "https://montagut.com/img/ets_megamenu/9f2ae29f52-visuel_collection_femme.jpg",
        "aesthetic1": "https://montagut.com/img/ets_megamenu/fcb59e8c97-visuel_collection_homme_.jpg",
        "aesthetic2": "https://montagut.com/img/ets_megamenu/d19ce13578-visuel_lookbook.jpg",
    },
    "5-octobre": {
        "hero": "https://international.franceclat.fr/wp-content/uploads/2023/01/BO3%20-%20ZOE%20PFEFFER.png",
        "aesthetic1": "https://international.franceclat.fr/wp-content/uploads/2023/01/COLLIERJJ%20-%20ZOE%20PFEFFER.png",
        "aesthetic2": "https://international.franceclat.fr/wp-content/uploads/2023/01/COLLIERLOVE%20-%20ZOE%20PFEFFER.png",
    },
    "forte-forte": {
        "hero": "https://www.forte-forte.com/cdn/shop/files/9995_rosegold_01.jpg?v=1782127768&width=2000",
        "aesthetic1": "https://www.forte-forte.com/cdn/shop/files/9995_rosegold_02.jpg?v=1782127768&width=2000",
        "aesthetic2": "https://www.forte-forte.com/cdn/shop/files/9995_rosegold_03.jpg?v=1782127768&width=2000",
    },
    "vanessa-bruno": {
        "hero": "https://www.vanessabruno.fr/img/uploads/pushs/img_boutique/VB/1/visuel_boutique_12_2.jpg",
        "aesthetic1": "https://www.vanessabruno.fr/img/uploads/pushs/img_boutique/VB/1/visuel_boutique_72_2.jpg",
        "aesthetic2": "https://www.vanessabruno.fr/img/uploads/pushs/img_boutique/VB/1/visuel_boutique_93_2.jpg",
    },
    "faliero-sarti": {
        "hero": "https://www.falierosarti.com/media/catalog/product/_/e/_e26-indossato_e262039-1385-1.jpg?width=1600",
        "aesthetic1": "https://www.falierosarti.com/media/catalog/product/_/e/_e26-indossato_e262079-89450-1.jpg?width=1600",
        "aesthetic2": "https://www.falierosarti.com/media/catalog/product/e/2/e230023_84059_faliero-sarti-look-book-fw-2023_241307_pp.jpg?width=1600",
    },
    "jerome-dreyfuss": {
        "hero": "https://www.jerome-dreyfuss.com/cdn/shop/files/4_5_RAPHIA-3.jpg?v=1779270512&width=1920",
        "aesthetic1": "https://www.jerome-dreyfuss.com/cdn/shop/files/akeneo_image_69f9c768ee318.jpg?v=1777978332&width=1772",
        "aesthetic2": "https://www.jerome-dreyfuss.com/cdn/shop/files/akeneo_image_69f9c768b8bfc.jpg?v=1777978331&width=1600",
    },
    "masons": {
        "hero": "https://masons.it/cdn/shop/collections/f8572b60f828d7e0d98960e961224a3d_6a197bad-1a24-4aea-80b5-b1084118e6a3.jpg?v=1765286806&width=1200",
        "aesthetic1": "https://masons.it/cdn/shop/collections/8795dd2b3afe11c9177b560e3bc2c09f_e70f7ae7-e28b-47cc-9ad7-f3563a28a1bf.jpg?v=1765286838&width=1200",
        "aesthetic2": "https://masons.it/cdn/shop/collections/MG_4707.jpg?v=1750749529&width=1200",
    },
    "seven": {
        "hero": "https://cdn.assets.prezly.com/65efafbe-2562-4ad3-b728-97caccc53ed3/-/preview/-/format/auto/Chloe%20Sevigny_7.jpg",
        "aesthetic1": "https://cdn.assets.prezly.com/0c0269b3-51b0-4d23-bd64-2ff4ac186804/-/preview/-/format/auto/Chloe%20Sevigny_4.jpg",
        "aesthetic2": "https://cdn.assets.prezly.com/cb8c71d9-17fe-4080-9209-68f224a7918d/-/preview/-/format/auto/Chloe%20Sevigny_5.jpg",
    },
    "newtone": {
        "hero": "https://newtone-brand.com/cdn/shop/files/newtone-brand-ss26-april-02_7d2ac670-4212-4aa7-b635-bcbf544bedaf.jpg?v=1776694642&width=2000",
        "aesthetic1": "https://newtone-brand.com/cdn/shop/files/newtone-brand-ss26-april-09_76baf3ad-b778-4ae1-8d61-ec9832ee6559.jpg?v=1776694642&width=2000",
        "aesthetic2": "https://newtone-brand.com/cdn/shop/files/BANNER-HEADER-STARLIGHT-FREEZE-SS26-MOBILE.jpg?v=1774607623&width=1600",
    },
    "bella-jones": {
        "hero": "https://www.bellajones.eu/img/home-pahe-header-def.png",
        "aesthetic1": "https://www.bellajones.eu/img/cms/130-1830.jpg",
        "aesthetic2": "https://www.bellajones.eu/img/cms/090-1233.jpg",
    },
    "laid-back": {
        "hero": "https://static.wixstatic.com/media/7acab7_6b2ac20207cc42c299d93ae48b682b7a~mv2_d_3500_2333_s_2.jpg/v1/fill/w_2000,h_1333,al_c,q_90,enc_auto/file.jpg",
        "aesthetic1": "https://static.wixstatic.com/media/ea3c3f_8eece03a14624c33a09f813aa517b8f5~mv2.jpg/v1/fill/w_2000,h_1333,al_c,q_90,enc_auto/file.jpg",
        "aesthetic2": "https://static.wixstatic.com/media/ea3c3f_8a71ea954cbe444fa958367bb2c52bbdf001.jpg/v1/fill/w_2000,h_1125,q_90,enc_auto/file.jpeg",
    },
    "momoni": {
        "hero": "https://cdn.momoni.com.filoblu.com/rx/q_100,w_1920,ofmt_webp/media/wysiwyg/16.momoni-cueva-long-silk-dress-cyclamen-back-sash-v-neck-elegant.jpg",
        "aesthetic1": "https://cdn.momoni.com.filoblu.com/rx/q_100,w_1920,ofmt_webp/media/wysiwyg/20.momoni-mesilla-silk-shirt-rancho-printed-trousers-magenta-look.jpg",
        "aesthetic2": "https://cdn.momoni.com.filoblu.com/rx/q_100,w_1920,ofmt_webp/media/wysiwyg/5.momoni-brooklyn-linen-shirt-romero-striped-trousers-sienna-look.jpg",
    },
    "lou-andrea": {
        "hero": "https://www.coolculture.it/cdn/shop/files/ai25-lou-andrea-sab25403.jpg?v=1759258840&width=1200",
        "aesthetic1": "https://www.coolculture.it/cdn/shop/files/ai25-lou-andrea-nc1942005.jpg?v=1759258833&width=1200",
        "aesthetic2": "https://www.coolculture.it/cdn/shop/files/ai25-lou-andrea-nv2574106.jpg?v=1759258811&width=1200",
    },
    "claris-virot": {
        "hero": "https://www.clarisvirot.com/img/cms/1_2.jpg",
        "aesthetic1": "https://www.clarisvirot.com/modules/kwkboxdesign/views/uploads/1-373-BIJOUX.jpg",
        "aesthetic2": "https://www.clarisvirot.com/modules/kwkboxdesign/views/uploads/1-15-COLLAB-MARINE-VIGNES.jpg",
    },
    "soeur": {
        "hero": "https://www.soeur.fr/cdn/shop/files/CAR0577HAILEY26SMAR05_1.jpg?v=1782744775&width=2000",
        "aesthetic1": "https://www.soeur.fr/cdn/shop/files/CHA1425MAGGIE26WNOI01_1.jpg?v=1780306910&width=2000",
        "aesthetic2": "https://www.soeur.fr/cdn/shop/files/SEM1438GIA26WNOI01_1.jpg?v=1784554792&width=2000",
    },
    "ct-plage": {
        "hero": "https://www.ct-plage.com/wp/wp-content/uploads/2026/02/26ssc-Home-thumb-827x1240.jpg",
        "aesthetic1": "https://www.ct-plage.com/wp/wp-content/uploads/2026/02/26ssc-Home-thumb-827x1240.jpg",
        "aesthetic2": "https://www.ct-plage.com/wp/wp-content/uploads/2026/02/26ssc-Home-thumb-827x1240.jpg",
    },
    "toral": {
        "hero": "https://toral-shoes.com/cdn/shop/files/loafers-toral-01_1600x.jpg?v=1767962821",
        "aesthetic1": "https://toral-shoes.com/cdn/shop/files/booties-toral-01_1600x.jpg?v=1767962818",
        "aesthetic2": "https://toral-shoes.com/cdn/shop/files/boots-toral-01_1600x.jpg?v=1767962816",
    },
    "bowery": {
        "hero": "https://www.bowery-nyc.com/cdn/shop/files/Sfondo_1.jpg?v=1774357846&width=1920",
        "aesthetic1": "https://www.bowery-nyc.com/cdn/shop/files/MG_6003.jpg?v=1712648065&width=1920",
        "aesthetic2": "https://www.bowery-nyc.com/cdn/shop/files/48BWPWB283CASTLEROCK_20437.jpg?v=1778579444&width=1920",
    },
    "la-nouvelle": {
        "hero": "https://media.modz.fr/pictures/2025/10-octobre/74457/modele3/74457_025.jpg?func=fit&w=1200",
        "aesthetic1": "https://media.modz.fr/pictures/2025/6398/modele3/6398520_1.jpg?func=fit&w=1200",
        "aesthetic2": "https://media.modz.fr/pictures/2025/6398/modele3/6398515_1.jpg?func=fit&w=1200",
    },
    "autry": {
        "hero": "https://cdn.shopify.com/s/files/1/0751/2837/files/AUT261WWLWUJ02-251_1_863baceb-80f7-446d-a35b-cb0c0f6b0687.webp?width=1200",
        "aesthetic1": "https://cdn.shopify.com/s/files/1/0751/2837/files/AUT261AULWOC01-010_1_98f40414-70d5-4ae4-b2b7-10ba1543d7fb.webp?width=1200",
        "aesthetic2": "https://cdn.shopify.com/s/files/1/0751/2837/files/AUT261WWLWUT39-054_1_6f259fae-ee21-43b9-b68c-ef4d0d415f33.webp?width=1200",
    },
    "inoui-editions": {
        "hero": "https://cdn.shopify.com/s/files/1/0617/5188/5990/files/ET231CR00_1.jpg?v=1765198286&width=1400",
        "aesthetic1": "https://cdn.shopify.com/s/files/1/0617/5188/5990/files/CA23NEP01_1.jpg?v=1764978238&width=1200",
        "aesthetic2": "https://cdn.shopify.com/s/files/1/0617/5188/5990/files/CA23PA01_1.jpg?v=1764941334&width=1200",
    },
    "knit-ted": {
        "hero": "https://knit-ted.com/cdn/shop/files/KNITTED_SUZOR_MG_3366_f95e6618-a9c3-45ba-85b0-e3738a8e097c.jpg?width=1400",
        "aesthetic1": "https://knit-ted.com/cdn/shop/files/KNITTED_HQ0941.jpg?width=1400",
        "aesthetic2": "https://knit-ted.com/cdn/shop/files/261P099_251_001_1.jpg?width=1200",
    },
    "les-petits-foulards": {
        "hero": "https://cdn.shopify.com/s/files/1/0702/3001/6268/files/DSC07022.jpg?v=1765893264&width=1400",
        "aesthetic1": "https://cdn.shopify.com/s/files/1/0702/3001/6268/files/DSC05555.jpg?v=1767625892&width=1400",
        "aesthetic2": "https://cdn.shopify.com/s/files/1/0702/3001/6268/files/LPF-Leo.jpg?v=1760517878&width=1200",
    },
    "post-co": {
        "hero": "https://cdn.shopify.com/s/files/1/0616/6187/2315/files/B765CE01-UUU-1.jpg?v=1758205783&width=1400",
        "aesthetic1": "https://cdn.shopify.com/s/files/1/0616/6187/2315/files/B765CE02-COF-1.jpg?v=1758205783&width=1200",
        "aesthetic2": "https://cdn.shopify.com/s/files/1/0616/6187/2315/files/B765CE02-KAK-1.jpg?v=1758205783&width=1200",
    },
    "mon-dada": {
        "hero": "https://mondadacollections.com/cdn/shop/collections/Mondada-location-2335.jpg?v=1697131485&width=1400",
        "aesthetic1": "https://mondadacollections.com/cdn/shop/files/174A7328.jpg?width=1400",
        "aesthetic2": "https://mondadacollections.com/cdn/shop/files/174A7438.jpg?width=1400",
    },
    "shan-shan": {
        "hero": "https://shan-shan.fr/cdn/shop/files/K4P4101_2.jpg?width=1400",
        "aesthetic1": "https://shan-shan.fr/cdn/shop/files/COUVERTURE_SITE_KUM_SHAN_5.png?width=1400",
        "aesthetic2": "https://shan-shan.fr/cdn/shop/files/CHOOSEVISUELSoct25_5.jpg?width=1200",
    },
    "essentiel-antwerp": {
        "hero": "https://api.essentiel-antwerp.com/media/catalog/category/Navigatie_shop_spring2026.jpg",
        "aesthetic1": "https://cdn.builder.io/api/v1/image/assets%2F661980337514468f8025436cda38935b%2F0937101882694990b4042b5834c48529?format=jpeg&width=1600",
        "aesthetic2": "https://api.essentiel-antwerp.com/media/catalog/category/BUILDER_DROPDOWNIMAGE_3.jpg",
    },
    "bord-de-leau": {
        "hero": "https://bdl.gr/wp-content/uploads/2022/05/JEWEL-MATI-XXS-NECKLACE-ALL.jpg",
        "aesthetic1": "https://bdl.gr/wp-content/uploads/2020/04/JEWEL-SARDINE-XXS-EARRING-SILVER-RED-MODEL2-.jpg",
        "aesthetic2": "https://bdl.gr/wp-content/uploads/2024/05/BoatMirror.jpg",
    },
}

REFERRERS = {
    "5-octobre": "https://www.5octobre.com/",
}

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

MAX_SIDE = 2000
WEBP_QUALITY = 90


def enlarge_url(url: str) -> str:
    """Ask CDNs for a larger derivative when the URL encodes a width."""
    url = re.sub(
        r"\?width=\d+&height=\d+&store=\w+&image-type=small_image",
        "?width=1600",
        url,
    )
    url = re.sub(r"([?&]width=)\d+", rf"\g<1>{MAX_SIDE}", url)
    url = re.sub(r"/m/\d+x0/", f"/m/{MAX_SIDE}x0/", url)
    url = re.sub(r"filters:quality\(\d+\)", "filters:quality(90)", url)
    url = re.sub(r"([?&,]q_)\d+", r"\g<1>90", url)
    return url


def image_size(path: Path) -> tuple[int, int]:
    out = subprocess.check_output(
        ["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(path)],
        text=True,
    )
    width = int(re.search(r"pixelWidth:\s+(\d+)", out).group(1))
    height = int(re.search(r"pixelHeight:\s+(\d+)", out).group(1))
    return width, height


def download(url: str, dest: Path, referer: str | None = None) -> None:
    headers = {"User-Agent": UA}
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(enlarge_url(url), headers=headers)
    with urllib.request.urlopen(req, context=CTX, timeout=45) as resp:
        data = resp.read()
    if len(data) < 5000:
        raise ValueError(f"File too small ({len(data)} bytes), likely not an image")
    dest.write_bytes(data)


def optimize(input_path: Path, output_path: Path, crop: str | None = None) -> None:
    del crop  # kept for call-site compatibility; no longer downscale-crops
    source = input_path
    resized = input_path.with_suffix(".resized.jpg")
    width, height = image_size(input_path)

    if max(width, height) > MAX_SIDE:
        subprocess.run(
            ["sips", "-Z", str(MAX_SIDE), str(input_path), "--out", str(resized)],
            check=True,
            capture_output=True,
        )
        source = resized

    subprocess.run(
        ["cwebp", "-q", str(WEBP_QUALITY), "-m", "6", str(source), "-o", str(output_path)],
        check=True,
        capture_output=True,
    )
    if resized.exists():
        resized.unlink()


def main() -> int:
    failed: list[str] = []
    ok = 0

    only = set(sys.argv[1:])
    sources_iter = (
        (s, src) for s, src in BRAND_SOURCES.items() if not only or s in only
    )
    # Photos déposées par la boutique : ne pas les réécraser au prochain téléchargement.
    curated = {
        "roberto-collina",
        "bord-de-leau",
        "philippe-model",
        "montagut",
        "forte-forte",
        "vanessa-bruno",
        "faliero-sarti",
        "jerome-dreyfuss",
        "masons",
        "seven",
        "laid-back",
        "momoni",
        "lou-andrea",
        "soeur",
        "ct-plage",
        "toral",
        "la-nouvelle",
        "post-co",
        "bellepiece",
        "dragon-diffusion",
        "laurence-bras",
        "margaux-lonnberg",
    }
    for slug, sources in sources_iter:
        if slug in curated:
            print(f"SKIP {slug}: photos boutique")
            continue
        brand_dir = BRANDS_DIR / slug
        brand_dir.mkdir(parents=True, exist_ok=True)

        for key, url in sources.items():
            filename = "hero" if key == "hero" else key.replace("aesthetic", "aesthetic-")
            raw_path = brand_dir / f"{filename}.raw"
            webp_path = brand_dir / f"{filename}.webp"

            crop = None
            if slug == "ct-plage" and key == "aesthetic1":
                crop = "top"
            elif slug == "ct-plage" and key == "aesthetic2":
                crop = "bottom"

            try:
                download(url, raw_path, REFERRERS.get(slug))
                new_w, new_h = image_size(raw_path)
                if webp_path.exists():
                    old_w, old_h = image_size(webp_path)
                    if new_w * new_h < old_w * old_h * 0.6:
                        print(
                            f"SKIP {slug}/{filename}: "
                            f"new {new_w}x{new_h} smaller than existing {old_w}x{old_h}"
                        )
                        raw_path.unlink(missing_ok=True)
                        continue
                optimize(raw_path, webp_path, crop)
                raw_path.unlink(missing_ok=True)
                ok += 1
                print(f"OK  {slug}/{filename}.webp")
            except Exception as exc:
                failed.append(f"{slug}/{filename}: {exc}")
                print(f"FAIL {slug}/{filename}: {exc}", file=sys.stderr)
                raw_path.unlink(missing_ok=True)

    print(f"\nDone: {ok} ok, {len(failed)} failed")
    if failed:
        for f in failed:
            print(f"  - {f}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
