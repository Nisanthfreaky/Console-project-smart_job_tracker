
from job_manager import add_job,view_jobs,update_status,delete_job,search_job,count_jobs,status_summary

def main():
    while True:
        print("\n==== Job Tracker ====")

        print("1. Add Job")
        print("2. View Jobs")
        print("3. Update Status")
        print("4. Delete Job")
        print("5. Search Job")
        print("6. Count Applications")
        print("7. View Status Summary")
        print("8. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_job()
        elif choice == "2":
            view_jobs()
        elif choice == "3":
            update_status()
        elif choice == "4":
            delete_job()
        elif choice == "5":
            search_job()
        elif choice == "6":
            count_jobs()
        elif choice == "7":
            status_summary()
        elif choice == "8":
            print("Good luck with your applications! 🚀")
            break
        else:
            print("Invalid choice. Please try again.")


main()