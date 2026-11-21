import nibabel as nib
import numpy as np
import scipy.ndimage as ndi   # pip install scipy

def clean_small_islands(data, organ_id, min_size=50):
    """
    Supprime les petites îles de l'organe 'organ_id'.
    Tout composant connexe de taille < min_size est remis à 0 (fond).
    Retourne : data_modifiee, nb_voxels_supprimes
    """
    mask = (data == organ_id)
    if not np.any(mask):
        return data, 0  # rien à faire

    # Label des composantes connexes
    labels, num = ndi.label(mask)

    if num <= 1:
        return data, 0  # qu'un seul bloc, pas de petites îles

    sizes = np.bincount(labels.ravel())
    # labels < min_size → à supprimer (sauf 0 = fond)
    small_labels = np.where(sizes < min_size)[0]

    removed = 0
    for lab in small_labels:
        if lab == 0:
            continue
        vox_mask = (labels == lab)
        removed += np.count_nonzero(vox_mask)
        data[vox_mask] = 0  # remettre au fond (air)

    return data, removed


def generate_ascii_digimouse(hdr_file, output_ascii, output_nifti_corrige=None,
                             min_size=50, organs_to_clean=None):
    # Charger le volume
    img = nib.load(hdr_file)
    data = img.get_fdata().astype(np.int16)

    # Si volume 4D → 3D
    if data.ndim == 4 and data.shape[3] == 1:
        data = data[:, :, :, 0]

    NX, NY, NZ = data.shape
    print(f"Dimensions trouvées : NX={NX}, NY={NY}, NZ={NZ}")

    DX, DY, DZ = img.header.get_zooms()[:3]
    print(f"Taille voxel : DX={DX:.4f} DY={DY:.4f} DZ={DZ:.4f} cm")

    unique_ids = np.unique(data)
    print(f"IDs d'organes trouvés avant nettoyage : {unique_ids}")

    # Si organs_to_clean n'est pas donné → on nettoie tous les IDs != 0
    if organs_to_clean is None:
        organs_to_clean = [oid for oid in unique_ids if oid != 0]

    print(f"Organes nettoyés : {organs_to_clean}")
    total_removed = 0

    for organ_id in organs_to_clean:
        data, removed = clean_small_islands(data, organ_id, min_size=min_size)
        print(f"  - Organe {organ_id} : {removed} voxels supprimés")
        total_removed += removed

    unique_ids_after = np.unique(data)
    print(f"IDs d'organes après nettoyage : {unique_ids_after}")
    print(f"Total de voxels supprimés : {total_removed}")

    # Sauvegarder aussi un NIfTI corrigé pour visualisation (optionnel mais utile)
    if output_nifti_corrige is not None:
        corr_img = nib.Nifti1Image(data.astype(np.int16), img.affine, img.header)
        nib.save(corr_img, output_nifti_corrige)
        print(f"📁 Volume corrigé sauvegardé : {output_nifti_corrige}")

    # --- Écriture ASCII ---
    with open(output_ascii, 'w') as f:
        for k in range(NZ):
            lines = []
            for j in range(NY):
                for i in range(NX):
                    lines.append(f"{i+1} {j+1} {k+1} {int(data[i,j,k])}\n")
            f.writelines(lines)
            print(f"Slice {k+1}/{NZ} terminé")

    print(f"✅ ASCII généré : {output_ascii}")


# Exemple d’utilisation
generate_ascii_digimouse(
    hdr_file="atlas_380x992x208.hdr",
    output_ascii="ascii_segm_digimouse_corrige.txt",
    output_nifti_corrige="atlas_380x992x208_corrige.nii.gz",
    min_size=50,              # seuil pour la taille des îles
    organs_to_clean=None      # None = tous les organes ≠ 0
    # par ex: organs_to_clean=[3,4,5] pour ne nettoyer que certains
)

