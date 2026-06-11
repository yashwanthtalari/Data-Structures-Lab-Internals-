def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    sorted_arr = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_arr.append(left[i])
            i += 1
        else:
            sorted_arr.append(right[j])
            j += 1

    sorted_arr.extend(left[i:])
    sorted_arr.extend(right[j:])
    return sorted_arr


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def display_menu():
    print("\nHospital Patient Record System")
    print("1. Add Patient IDs")
    print("2. Sort Patient IDs")
    print("3. Search Patient ID")
    print("4. Display Sorted Records")
    print("5. Exit")


def main():
    patient_ids = []
    sorted_ids = []
    is_sorted = False

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            ids_input = input(
                "Enter patient IDs separated by spaces: ").strip()
            if not ids_input:
                print("No IDs entered.")
                continue

            try:
                new_ids = [int(id_str) for id_str in ids_input.split()]
                patient_ids.extend(new_ids)
                is_sorted = False
                print(f"Added {len(new_ids)} patient ID(s).")
            except ValueError:
                print("Please enter valid integer IDs.")

        elif choice == "2":
            if not patient_ids:
                print("No patient IDs to sort.")
                continue

            sorted_ids = merge_sort(patient_ids)
            is_sorted = True
            print("Patient IDs sorted successfully.")

        elif choice == "3":
            if not patient_ids:
                print("No patient IDs available to search.")
                continue

            if not is_sorted:
                print("IDs are not sorted yet. Sorting now before search.")
                sorted_ids = merge_sort(patient_ids)
                is_sorted = True

            try:
                target = int(input("Enter patient ID to search: ").strip())
            except ValueError:
                print("Please enter a valid integer ID.")
                continue

            index = binary_search(sorted_ids, target)
            if index != -1:
                print(
                    f"Patient ID {target} found at index {index} in sorted records.")
            else:
                print(f"Patient ID {target} not found.")

        elif choice == "4":
            if not patient_ids:
                print("No patient IDs to display.")
                continue

            if not is_sorted:
                print("Sorting IDs before display.")
                sorted_ids = merge_sort(patient_ids)
                is_sorted = True

            print("\nSorted Patient IDs:")
            print(" ".join(str(pid) for pid in sorted_ids))

        elif choice == "5":
            print("Exiting the patient record system.")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 5.")


if __name__ == "__main__":
    main()
