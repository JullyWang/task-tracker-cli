## Project Structure

task-tracker/
│
├── src/       
│   ├── service.py      
│   ├── storage.py    
    └── cli.py
│
├── data/
│   └── db.json
│
└── tests/
    ├── test_service.py
    └── test_storage.py

## Data Structure


## Taks Properties

- `id`: A unique identifier for the task
- `description`: A short description of the task
- `status`: The status of the task (todo, in-progress, done)
- `createdAt`: The date and time when the task was created
- `updatedAt`: The date and time when the task was last updated

