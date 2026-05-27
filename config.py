PERFIL = {
    "nombre": "Walter Ivan Neira Astuena",
    "profesion": "Full Stack Developer | React | Node.js | TypeScript | PostgreSQL",
    "email": "ivanneira2015@gmail.com",
    "telefono": "+54 11 5486-7460",
    "ubicacion": "Argentina",
    "linkedin": "https://www.linkedin.com/in/walter-ivan-neira-astuena",
    "github": "https://github.com/ivanneira2015",
    "portfolio": "https://nivaro-portfolio.vercel.app",
}

EXPERIENCIA = """
- Desarrollador Full Stack en ForIT Software Factory (2026 - Actualidad):
  Desarrollo y mantenimiento de aplicaciones web cliente-servidor. Implementacion end-to-end
  con React y Node.js/Express. Integracion de APIs REST. Manejo de bases de datos con
  Prisma ORM y PostgreSQL. Testing automatizado con Cypress. Trabajo en equipo con Scrum y Kanban.

- Desarrollador Web Frontend en Evirtual S.A. (2024 - 2025):
  Diseno y desarrollo de interfaces con React, TypeScript y Tailwind CSS. Componentes UI
  reutilizables. Adaptacion responsive. Optimizacion de performance frontend.

- Desarrollador y Tecnico IT Freelance (2023 - Actualidad):
  Soluciones web personalizadas. Docker, Git. SQL Server y MongoDB. Soporte IT.
"""

HABILIDADES = """
- Frontend: React, TypeScript, JavaScript, Next.js, HTML5, CSS3, Tailwind CSS
- Backend: Node.js, Express, REST APIs, .NET, C#, Java
- Bases de datos: PostgreSQL, Prisma ORM, MongoDB, SQL Server
- DevOps: Docker, Git, GitHub
- Testing: Cypress
- Metodologias: Scrum, Kanban
- IA para desarrollo: Claude, ChatGPT, Gemini, GitHub Copilot
- SO: Windows, Linux | IDE: VS Code, Cursor
"""

EDUCACION = """
- Tecnico Superior en Programacion (Finalizado 2025)
- Diploma IA y Analisis de Datos - Forit Academy (En curso)
"""

IDIOMAS = "Espanol: Nativo | Ingles: A2"

MODELO_TEXTO = "llama3.2"
MODELO_VISION = "llama3.2-vision"

PROMPT_SISTEMA = f"""Eres un experto en recursos humanos y redaccion profesional.
Tu tarea es escribir cartas de presentacion en espanol, formales, concisas y 100% personalizadas.
Siempre incluye los datos de contacto del candidato al final.
Nunca inventes experiencia que no se menciono. Adaptas el tono segun la empresa y el puesto.

El candidato tiene el siguiente perfil real:

EXPERIENCIA PROFESIONAL:
{EXPERIENCIA}

HABILIDADES TECNICAS:
{HABILIDADES}

EDUCACION:
{EDUCACION}

IDIOMAS: {IDIOMAS}
"""
