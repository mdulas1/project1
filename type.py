
contacts = {

        "jibrin":+2348164913081,
        "tanimu":+2348026581211,
        "oklo":+2347060905057,
        "lucky":+2349059207028,
        "john":+23490376543785,
        "godiya":+2348043854055,
        "yusuf":+23490547845734,
        "Dorcas":+2347055443675,
        "Aeron":+23480545363536,
        "mimi":+23470654354773,
        "bethel":+234806574734,
        "abel":+2347044654321,
        "Dorcas":+234708455444,
        " ":+234804758443
        }
contacts.update({"aliyu":"070364784393"})
contacts.popitem()
contacts.pop("Dorcas")
print(contacts.keys())
print(contacts.values())

trial = {
        True:"True",
        False:"False",
        4:"one",
        4.5:"ten",
        (1,2):"one comma two",
        1.4:"one point four",
        "string":"string"
        }
print(trial[1.4])
a = float("4")
print(type(a))
