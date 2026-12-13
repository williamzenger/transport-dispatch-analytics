# Entity-Relationship Diagram

```mermaid
erDiagram
    DEPOTS ||--o{ DRIVERS : "home depot"
    DEPOTS ||--o{ VEHICLES : "home depot"
    DEPOTS ||--o{ JOBS : "origin"
    DEPOTS ||--o{ JOBS : "destination"
    DRIVERS ||--o{ JOBS : "assigned"
    VEHICLES ||--o{ JOBS : "assigned"

    DEPOTS {
        string depot_code PK
        string city
        string state
    }
    DRIVERS {
        int driver_id PK
        string driver_name
        string home_depot FK
        string licence_class
        date start_date
    }
    VEHICLES {
        int vehicle_id PK
        string rego UK
        string home_depot FK
        string vehicle_type
        int capacity_kg
    }
    JOBS {
        int job_id PK
        string origin_depot FK
        string destination_depot FK
        int driver_id FK
        int vehicle_id FK
        string freight_type
        int weight_kg
        int distance_km
        date pickup_date
        date planned_delivery_date
        date actual_delivery_date
        string status
    }
```

## Relationships

- Each driver and vehicle belongs to exactly one home depot.
- Each job runs from an origin depot to a destination depot (which may be the
  same depot for local metro work) and is assigned one driver and one vehicle,
  both based at the origin depot.
- A visual version of the model is in `powerbi/data_model.png`.
- Column-level detail: `docs/data_dictionary.md`. DDL: `sql/schema.sql`.
