"""UST Trainee Project -- Sprint 1 production CLI."""

def get_batch_info():
    return {
        "batch_name": "UST Pre-Onboarding Python Full-Stack",
        "trainee_count": 1,
        "start_date": "2026-12-08"
    }

def get_summary():
      return {
        "project": "UST Trainee Project",
        "sprint": "Sprint 1",
        "status": "In Progress"
    }
    

def main():
    print("Welcome to UST Trainee Project!")
    
    print(get_batch_info())


if __name__ == "__main__":
    main()
