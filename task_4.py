def merge_guest_lists(*lists):
    all_names = []
    for i in lists:
        for name in i:
            all_names.append(name)
    all_names = list(set(all_names))
    all_names.sort()
    return all_names
friend_Facebook = ["Вова", "Богдан", "Артем", "Дмитро", "Юлія"]
friend_Instagram = ["Сергій", "Ганна", "Вова", "Артем"]
friend_Telegram = ["Богдан", "Артур"]
print(merge_guest_lists(friend_Telegram, friend_Instagram, friend_Facebook))
