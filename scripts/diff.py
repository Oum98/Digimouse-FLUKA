import nibabel as nib
import numpy as np

# Charger les volumes
orig_img = nib.load("atlas_380x992x208.hdr")
corr_img = nib.load("atlas_380x992x208_corrige.nii.gz")

orig = orig_img.get_fdata().astype(np.int16)
corr = corr_img.get_fdata().astype(np.int16)

# Si l'un des volumes est 4D (avec dernière dim = 1), on le passe en 3D
if orig.ndim == 4 and orig.shape[3] == 1:
    orig = orig[:, :, :, 0]

if corr.ndim == 4 and corr.shape[3] == 1:
    corr = corr[:, :, :, 0]

print("Shape orig :", orig.shape)
print("Shape corr :", corr.shape)

# Vérification finale
if orig.shape != corr.shape:
    raise RuntimeError("Les deux volumes n'ont pas la même taille, impossible de faire la différence.")

# Voxels différents entre original et corrigé
diff = (orig != corr).astype(np.int16)

# Sauvegarde
diff_img = nib.Nifti1Image(diff, orig_img.affine)
nib.save(diff_img, "difference_voxels.nii.gz")

print("✅ difference_voxels.nii.gz généré !")

