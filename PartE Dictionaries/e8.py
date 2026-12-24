#task8


settings = {"theme": "dark"}
print(settings.setdefault("theme", "light"))
print(settings.setdefault("font", "Arial"))
print(settings)
# Theme stays dark because it already exists.