s = input("Введите строку: ")
glasnye = "аеёиоуыэюяaeiouyАЕЁИОУЫЭЮЯAEIOUY"
result = ""
i = 0
while i < len(s):
    if s[i] not in glasnye:
        result += s[i]
    i += 1
print(result)
