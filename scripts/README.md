# Boletín "Novedades de los laboratorios" — Peptigene

Generador reutilizable de boletines informativos con la identidad Peptigene, para
difundir novedades **públicas** de laboratorios oficiales (con atribución de la fuente).

## Uso

```bash
python3 scripts/boletin_novedades.py
```

Genera `public/Novedades_<slug>_Peptigene.pdf`.

## Cómo crear un boletín de otro laboratorio

Edita, en la parte superior de `scripts/boletin_novedades.py`:

1. **`ISSUE`** — `lab`, `event`, `source`, `date`, `hero`, `lead`, `slug`.
2. **`HIGHLIGHTS`** — hasta 4 pares `("cifra", "descripción")` para las tarjetas destacadas.
3. **`SECTIONS`** — lista de `(título, bloques)`. Cada bloque es:
   - `("p", "texto…")` — párrafo (admite `<b>`).
   - `("b", ["punto 1", "punto 2", …])` — lista con viñetas.
   - `("kv", [("etiqueta", "valor"), …])` — tabla de datos de 2 columnas.

## Buenas prácticas

- **Siempre atribuye la fuente real.** Peptigene solo recopila/difunde novedades
  públicas con fines informativos; incluir la línea de no afiliación ya viene en la plantilla.
- Usa únicamente datos de la presentación/comunicado **público** del laboratorio.
- Requiere `reportlab` y la fuente DejaVu Sans (ya presentes en el entorno).
