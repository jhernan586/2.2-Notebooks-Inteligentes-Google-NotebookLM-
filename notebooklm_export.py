# Proyecto 3 - NotebookLM Export
# Simulación de sesión completa del Notebook

### Carga de documentos
documents = [
    "document_1.pdf",
    "document_2.txt",
    "dataset_sample.csv"
]

### Ejemplo de interacción 1: Resumen
summary = """
NotebookLM generó un resumen claro del documento 1,
enfatizando conceptos clave: arquitectura de IA, modelos
generativos, entrenamiento y aplicaciones. El modelo
identificó correctamente las relaciones causa–efecto y
propuso aplicaciones relevantes.
"""

### Ejemplo de interacción 2: Q&A fundamentado
qa_example = {
    "question": "¿Cuáles son los beneficios del enfoque generativo?",
    "response": """
Los beneficios principales incluyen:
1. Reducción del tiempo de producción.
2. Automatización de tareas cognitivas.
3. Personalización contextual.
4. Mejora de productividad y eficiencia.
"""
}

### Ejemplo de interacción 3: Explicación tipo tutor
tutor_output = """
El documento presenta el concepto de 'aprendizaje profundo'.
NotebookLM lo explica mediante analogías:
- ‘Como un cerebro con muchas capas’,
- ‘como un sistema que aprende representaciones’.
"""

print("Sesión NotebookLM cargada.")
