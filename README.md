# 📦 Proyecto E-commerce Analytics con Spark, AWS y Tableau

## 📖 Descripción
Este proyecto implementa un **pipeline de datos end-to-end** para simular, procesar y analizar información de un e-commerce internacional ficticio.  
El objetivo es demostrar habilidades en **generación de datos sintéticos**, **procesamiento distribuido con PySpark**, **almacenamiento en AWS S3**, **consultas analíticas con Amazon Athena** y **visualización en Tableau**.

El flujo de trabajo completo abarca:
1. **Generación** de transacciones con datos ficticios usando *Faker*.
2. **Procesamiento y limpieza** en *Google Colab* con *Apache Spark*.
3. **Almacenamiento** optimizado en *AWS S3* en formato Parquet.
4. **Consulta** de los datos en *Amazon Athena*.
5. **Visualización** y análisis en *Tableau*.

---

## 🎯 Objetivos del Proyecto
- Simular un dataset de ventas con características realistas de un e-commerce global.
- Procesar y enriquecer datos con **PySpark** para análisis posterior.
- Integrar un flujo de carga en la nube con **AWS S3**.
- Aplicar **consultas SQL en Athena** para obtener métricas clave.
- Diseñar un **dashboard en Tableau** que sirva para toma de decisiones.

---

## 🛠️ Herramientas Utilizadas
- **Python** → Scripts de generación y procesamiento.
- **Faker** → Datos ficticios de clientes, países, categorías y precios.
- **Apache Spark** (PySpark) → Limpieza y transformación masiva.
- **Google Colab** → Entorno de procesamiento distribuido en la nube.
- **AWS S3** → Data lake para almacenamiento escalable.
- **Amazon Athena** → Motor SQL serverless sobre datos en S3.
- **Tableau** → Creación de dashboards interactivos.

---
## 🔄 Pipeline del Proyecto
![Pipeline](images/pipeline.png)

---

## 📊 Dashboard
![Dashboard](images/dashboard.png)  

El dashboard contiene:
- **KPI Anuales**: Total de ventas anual ($42M).
- **Promedio Mensual** de ventas.
- **Órdenes Totales** procesadas.
- **Ticket Promedio** por transacción.
- **Ventas mensuales** (tendencia temporal).
- **Ventas por país** (ranking de mercado).
- **Ventas por categoría** (segmentación de producto).
- **Mapa geográfico** de ventas.

---

## 📈 Insights Obtenidos

### 🌍 A nivel países:
- **Italia** lidera las ventas con más de **5M**, mostrando un mercado muy sólido.
- **México** y **Brasil** siguen como segundo y tercer mercado, con ventas cercanas a los **4M**.
- **Argentina** se encuentra al final del ranking con menos de **2M**, indicando potencial de crecimiento con estrategias de marketing.
- La **distribución geográfica es amplia**, lo que demuestra un e-commerce globalizado con penetración en Europa, América y parte de Asia.

### 🛒 A nivel categorías:
- **Home & Kitchen** domina las ventas con más de **$3.3M**, reflejando gran interés en artículos para el hogar.
- **Electronics** y **Sports** mantienen posiciones sólidas, pero con margen para expansión.
- Categorías como **Books** o **Toys** muestran menor facturación, lo que podría representar nichos a potenciar.

### 💳 Métricas operativas:
- **Ticket promedio** estable, lo que indica precios consistentes a lo largo del año.
- Estacionalidad marcada: picos de ventas en ciertos meses que podrían corresponder a campañas o eventos especiales.
- Crecimiento constante de órdenes, lo que sugiere retención de clientes y adquisición de nuevos.

---

## 📌 Conclusiones
- **Italia y México** deberían ser prioridad para campañas de fidelización, mientras que **Argentina y Perú** requieren estrategias de captación.
- **Home & Kitchen** es la categoría más rentable y merece mantener la inversión en promoción.
- La infraestructura del pipeline permite **escalar fácilmente** para incorporar datos reales en el futuro.
- La combinación de **PySpark + S3 + Athena + Tableau** ofrece un ecosistema potente y de bajo costo para análisis de datos en empresas.

---

## 👨‍💻 Autor

**Octavio Alvarez**  
Data Engineer | Data Analyst | Big Data & Analytics Enthusiast  

🔗 [LinkedIn](https://www.linkedin.com/in/octavio-alvarez-6a229b223/)  

