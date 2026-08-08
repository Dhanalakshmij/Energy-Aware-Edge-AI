models=[
    {"name":"TinyModel","acc":.86,"latency":10,"energy":1.2},
    {"name":"MediumModel","acc":.91,"latency":25,"energy":2.5},
    {"name":"HeavyModel","acc":.95,"latency":60,"energy":5.0}
]
battery=25
chosen=min(models,key=lambda m:(m["energy"] if battery<30 else -m["acc"]))
print("Selected:",chosen)
