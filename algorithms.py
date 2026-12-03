
def merge_sort(expenses):
    """Sort expenses by amount in ascending order."""

    if len(expenses) <= 1:
        return expenses

    middle = len(expenses) // 2

    left = merge_sort(expenses[:middle])
    right = merge_sort(expenses[middle:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if float(left[i]["Amount"]) <= float(right[j]["Amount"]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def linear_search(expenses, transaction_id):
    """Find an expense using its transaction ID."""

    for expense in expenses:
        if str(expense["Transaction_ID"]) == str(transaction_id):
            return expense

    return None
