import reflex as rx

def buttonlink(src="", href="", title="", desc="") :
    return rx.link(
        rx.badge(
            rx.box(
                rx.image(
                    src=src,
                    object_fit="cover",
                    # margin_top="-5px",
                    scale="50%",
                    draggable=False,
                    on_context_menu=rx.prevent_default,
                ),
                height="55px",
                width="55px",
                bg="#00000000",
            ),
            rx.vstack(
                rx.heading(
                    title,
                    size="2",
                    color="#FFFFFF"  
                ),
                rx.text(
                    desc,
                ),
                gap="0"
            ),
            width="200px",
            border_radius="2px",
            border_width="1px",
            border_color="#303030",
            padding="0px",
            justify_content="flex-start",
            align_items="center",
            bg="#202020",
            _hover={
                "bg": "#303030"
            }
        ),
        href=href,
        is_external=True,
        #scale="85%",
        # _hover={
        #     "opacity" : "0.7",
        #     #"transform" : "scale(1.01)"
        # }
    )
