# Procedencia de los datos

No modificar ni sobrescribir: si se actualizan, guardar con otro nombre.

## Clave de Coloma de 1622 (Cyphersolver)

- **Obra:** Brice Dudout (Europe chiffrée), clave C04 de `targets/coloma1622`, 2026. Reconstruida con agentes de IA (Claude) a partir de
  descifrados de la época. Su autor la declara **parcial, no validada**.
- **Derechos:** CC BY 4.0, según la primera línea del propio archivo. El repositorio en conjunto lleva licencia MIT.
- **Permiso de descarga:** persona usuaria, 2026-12-25.
- **URL:** https://github.com/dbourdeau/cyphersolver/blob/69c927edab5d6cfb7f48febba80e0c8151bd9ffa/targets/coloma1622/key.tsv

| Archivo | Bytes | Hora | SHA-256 |
|:---|:---:|:---:|:---|
| `raw/coloma1622/key.tsv` | 3.761 | 2026-12-25 16:33 | `d35e296f35d6569c3ca8c73562a9c15f2cb00243e8e655d6d7e776ce8f0e222f` |

**Comprobado:** huella git igual a la del repositorio (`cf8fa1443237cc9f1c8f804dc86f3fde47e2c0cc`).

## Biblioteca Nacional de España, Mss/9373, imágenes 238 a 240

- **Obra:** «Papeles varios», s. XVI-XVIII, [253] h., signatura MSS/9373, identificador corto 0146441970. El visor tiene 258 imágenes.
- **Ficha:** https://bnedigital.bne.es/bd/card?oid=0000139724&site=bdh
- **Visor:** `https://bnedigital.bne.es/bd/es/viewer?id=b6409894-a5da-485e-ad40-e1244321b08d&page=N` (N es el número de imagen).
- **Derechos** (leídos en el visor el 2026-12-25): «Obra en dominio público. CC BY 4.0 o equivalente. Atribución a la Biblioteca Nacional
  de España»; uso gratuito, sin autorización previa.
- **Permiso de descarga:** persona usuaria, 2026-12-25, para estas tres imágenes y ninguna más.
- **Cómo:** botón «Descargar», opción «PDF de esta página», de una en una. El servidor llama igual a todos (`Papeles-varios.pdf`); aquí solo se
  ha cambiado el nombre. La 239 y la 240 se pidieron dos veces, porque la primera copia no llegó a la carpeta.

| Archivo | Imagen | Folios (izq. / dcha.) | Bytes | Dimensiones (px) | Hora | SHA-256 |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| `raw/bne_mss9373_img238.pdf` | 238 | otro documento / 235r | 339.394 | 1942 × 1510 | 16:33 | `04f561ffb79a04cdb95497121b9e2296e1ced38d84e71a7fc41fd62a862b703c` |
| `raw/bne_mss9373_img239.pdf` | 239 | 235v / 236r | 424.604 | 1942 × 1510 | 16:45 | `85a6cbe011625d2039181b8454fcd1deed724f61efed0334108cf80060f9e8ad` |
| `raw/bne_mss9373_img240.pdf` | 240 | 236v / otro documento (237r) | 399.401 | 1942 × 1510 | 16:46 | `4dae53363bbd332b8efd25b0221aa5c2677d223aeade14e41f2aa1d3df67579d` |

**Comprobado:** los tres abren, tienen una sola página con una sola imagen JPEG, y son las páginas esperadas (foliación 235, 236 y 237 visible
en los rectos; fecha «2 de Jul.º 1624» en el 235r).

## Copias del proyecto de 1687 (sin descarga nueva)

- `referencia/pg2000_es_quijote.txt`: *Don Quijote*, Project Gutenberg 2000. SHA-256 `8a3738c61aa507f2319fad526a886c2de74c17c7ba1d64726c53d3591fa62321`.
- `analisis/buscador_filas.py`, `buscador_amplio.py`, `cifra_comun.py` y `resultados/prueba_tablas_compatibles_aceptadas.csv`: motor y tablas de control de
  aquel proyecto, copiados el 2026-12-25 sin cambios.
