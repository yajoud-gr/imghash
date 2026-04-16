import pathlib
import imghash

BASE = pathlib.Path(__file__).parent.absolute()
IMAGES = {
    BASE
    / pathlib.Path(
        "1Mcolors.jpg"
    ): "d5a6050684d6684da3c7fb6cf5e67c1af68285b31823f058302218058c2b2b5b",
    BASE
    / pathlib.Path(
        "1Mcolors-float.jpg"
    ): "72e969430e7e4221fb3121a958bf76300420e60e5801a910d381996640dfdead",
    BASE
    / pathlib.Path(
        "transparent.png"
    ): "e9c95c5e48c862df8309e106a848b21040e4fb897731e944523f55408fd4b643",
}


def test_get_hash():
    for img_path, img_hash in IMAGES.items():
        assert imghash.get_hash(img_path).hexdigest() == img_hash
