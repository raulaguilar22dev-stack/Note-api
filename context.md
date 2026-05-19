# API notas

core de funciones:

- crear una nota
- Obtener la lista de mis notas
- obtener una nota especifica
- editar una nota existente
- eliminar una nota

Busqueda y filtrado

- buscar notas por texto
- filtrar notas por:
  - etiqueta(tag)
  - estado (archivada /no archivada)
  - favoritas

Etiquetas

- Agregar etiquetas una nota
- quitar etiquetas de una nota
- listar todas las etiquetas existente
- obtener notas asociadas a una etiqueta

Estados de la nota

- Marcar / desmarcar como favoritas
- archivar/ desarchivar una nota

Organizacion

- ordenar notas por:
  - fecha de creacion
  - fecha de actualizacion
- soportar paginacion en el listado de notas

---

# keke

notas-json:

```JSON
{
  id: int,
  title: str,
  content: str,
  tags: ["tag_id"],
  is_favorite: boolean,
  is_state: boolean,
  created_at: date,
  updated_at: date
}
```

tags-json:

```JSON
{
  id: int,
  name: str,
  created_at: date,
  updated_at: date
}
```

endpoints:

## Notes

```HTTP
GET    /notes
GET    /notes/:id
POST   /notes
PATCH  /notes/:id
DELETE /notes/:id
```

## Tags

```HTTP
POST /tags
GET /tags
GET /tags/Lid
PATCH /tags/:id
DELETE /tags/:id
```
