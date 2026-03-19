import splitfolders
from agrismart.config import RAW_DATA_DIR, PROCESSED_DATA_DIR

splitfolders.ratio(input=RAW_DATA_DIR,
                   output=PROCESSED_DATA_DIR,
                   seed=42,
                   ratio=(.7, .15, .15),
                   group_prefix=None)

print("Découpage terminé avec succès !")

