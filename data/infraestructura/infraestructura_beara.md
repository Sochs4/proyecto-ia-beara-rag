# Infraestructura de Beara

Beara utiliza Docker para empaquetar la aplicación RAG en un contenedor.

El Dockerfile usa Python 3.11, instala las dependencias desde requirements.txt, copia el código del proyecto y ejecuta Streamlit en el puerto 8501.

El archivo docker-compose.yml define el servicio beara, expone el puerto 8501, usa la variable de entorno GROQ_API_KEY y permite levantar el sistema con docker-compose.

El archivo kubernetes-deployment.yaml define un Deployment con dos réplicas, un contenedor beara-rag, el puerto 8501 y un Service tipo LoadBalancer para exponer la aplicación.

La infraestructura permite desplegar Beara de forma portable, escalable y configurable mediante variables de entorno.