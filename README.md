# 💰 Wallet Analytics

Una aplicación Full-Stack de Data Engineering para análisis de gastos personales.
Este proyecto simula transacciones, las almacena en una base de datos SQL y las visualiza en un Dashboard interactivo.

## 🏗️ Arquitectura del Sistema

```mermaid
graph TD
    %% Estilos
    classDef storage fill:#f9f,stroke:#333,stroke-width:2px,color:black;
    classDef logic fill:#bbf,stroke:#333,stroke-width:2px,color:black;
    classDef view fill:#bfb,stroke:#333,stroke-width:2px,color:black;
    classDef core fill:#ff9,stroke:#333,stroke-width:4px,color:black;

    %% Nodos
    MOD[models.py<br>📍 REGLAS/MOLDE]:::core
    DB[(wallet.db<br>🗄️ DATOS)]:::storage
    
    %% Inputs
    SCRIPT[generar_datos.py<br>🤖 Script Automático]:::logic
    API[main.py<br>🧠 Servidor API]:::logic
    
    %% Outputs
    DASH[dashboard.py<br>📊 Pantalla Visual]:::view

    %% Relaciones
    SCRIPT -->|1. Importa las reglas| MOD
    API -->|1. Importa las reglas| MOD
    
    SCRIPT -->|2. Escribe masivamente| DB
    API -->|2. Escribe una por una| DB
    
    DB -.->|3. Lee los datos| DASH