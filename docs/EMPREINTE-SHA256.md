# Vérifier l'empreinte SHA-256 d'un fichier

Cet outil lit un fichier local par blocs et affiche son empreinte SHA-256. Il ne modifie pas le fichier et ne transmet ni contenu ni résultat sur Internet. Python 3.8 ou ultérieur est nécessaire.

## Utilisation

Depuis la racine du dépôt :

```powershell
python scripts\empreinte_sha256.py "C:\chemin\vers\fichier.zip"
```

Pour comparer avec une valeur de 64 caractères hexadécimaux obtenue auprès d'une source fiable :

```powershell
python scripts\empreinte_sha256.py "C:\chemin\vers\fichier.zip" --attendu "COLLER_ICI_L_EMPREINTE"
```

Remplacer le chemin et la valeur d'exemple. Le code de sortie est `0` pour une lecture réussie et, si demandée, une comparaison identique; `1` si les empreintes diffèrent; `2` en cas d'erreur d'argument ou de lecture.

Une empreinte identique confirme que le fichier correspond à la valeur comparée, mais **ne prouve pas** que le fichier est sûr ni que l'émetteur est authentique. Une valeur publiée sur la même page compromise que le fichier ne constitue pas une source indépendante. Pour établir la provenance, vérifier les signatures et canaux officiels quand ils existent.

Les fichiers et empreintes personnels peuvent être sensibles : ne pas les ajouter au dépôt public. L'outil ne détecte pas les modifications simultanées d'un fichier pendant sa lecture; fermer les applications qui l'écrivent avant la vérification.

Documentation de la bibliothèque standard : [`hashlib`](https://docs.python.org/3/library/hashlib.html), consultée le 18 décembre 2026.

Pour une variante PowerShell, voir également le [vérificateur du dépôt téléchargement](https://github.com/secouworld/telechargement/blob/main/scripts/Test-DownloadHash.ps1).
