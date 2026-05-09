# Guía de Contribución

¡Gracias por tu interés en contribuir a este proyecto!  
Al tratarse de un trabajo académico, las contribuciones están orientadas principalmente a **mejoras técnicas, corrección de errores y documentación**.

---

## 🛠️ Cómo contribuir

1. Haz un **fork** del repositorio.
2. Crea una rama descriptiva:
   ```bash
   git checkout -b mejora/descripcion-breve
   ```
3. Realiza tus cambios y haz commit con mensajes claros:
   ```bash
   git commit -m "feat: descripción del cambio"
   ```
4. Sube tu rama y abre un **Pull Request** describiendo qué cambiaste y por qué.

---

## 📋 Convención de commits

| Prefijo   | Uso                                      |
|-----------|------------------------------------------|
| `feat:`   | Nueva funcionalidad                      |
| `fix:`    | Corrección de errores                    |
| `docs:`   | Cambios en documentación                 |
| `refactor:` | Mejora de código sin cambiar comportamiento |
| `test:`   | Añadir o corregir pruebas               |

---

## ✅ Buenas prácticas

- Mantén el estilo del código existente (PEP 8).
- Comenta las secciones no obvias del código.
- No subas imágenes de `data/` ni el modelo `trainer.yml` al repositorio.
- No incluyas el archivo `.xml` del clasificador Haar (se descarga por separado).
