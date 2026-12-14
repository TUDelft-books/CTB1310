def setup(app):
    def add_html_handlers(app):
        if app.builder.name == "singlehtml":
            handlers = app.registry.translation_handlers
            singlehtml = handlers.setdefault("singlehtml", {})
            for node, visitor in handlers.get("html", {}).items():
                singlehtml.setdefault(node, visitor)

    app.connect("builder-inited", add_html_handlers)