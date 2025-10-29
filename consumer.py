from tiled.client import from_uri, show_logs

client = from_uri('http://localhost:8000', api_key='secret')
show_logs()


def on_new_child(update):
    child = update.child()
    print(child)
    sub = child.subscribe()
    if child.structure_family == "container":
        # Recursively subscribe to updates.
        sub.child_created.add_callback(on_new_child)
    else:
        sub.new_data.add_callback(on_new_data)
    sub.start_in_thread(1)


def on_new_data(update):
    try:
        if update.type == "array-ref":
            print(f"{update.patch = }")
            print(update.data())
    except Exception as err:
        print(err)


catalog_sub = client.subscribe()
catalog_sub.child_created.add_callback(on_new_child)
catalog_sub.start()
