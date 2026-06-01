import reflex as rx


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "LUMERIA",
                        class_name="font-['Cormorant_Garamond'] text-4xl tracking-[0.3em] text-stone-100 font-light mb-3",
                    ),
                    rx.el.p(
                        "AI ATELIER · EST. 2025",
                        class_name="text-[10px] tracking-[0.4em] text-amber-200/70 font-light mb-6",
                    ),
                    rx.el.p(
                        "An intelligent fashion atelier where artificial intelligence meets the timeless craft of haute couture.",
                        class_name="text-sm text-stone-400 font-light leading-relaxed max-w-sm",
                    ),
                    class_name="col-span-2 md:col-span-2",
                ),
                rx.el.div(
                    rx.el.h4(
                        "Maison",
                        class_name="text-[10px] tracking-[0.3em] uppercase text-amber-200/70 mb-5 font-light",
                    ),
                    rx.el.ul(
                        rx.el.li(
                            rx.el.a(
                                "Heritage",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "Atelier",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "Sustainability",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "Press",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        class_name="space-y-3",
                    ),
                ),
                rx.el.div(
                    rx.el.h4(
                        "Service",
                        class_name="text-[10px] tracking-[0.3em] uppercase text-amber-200/70 mb-5 font-light",
                    ),
                    rx.el.ul(
                        rx.el.li(
                            rx.el.a(
                                "Concierge",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "Shipping",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "Returns",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        rx.el.li(
                            rx.el.a(
                                "Care Guide",
                                href="#",
                                class_name="text-stone-400 hover:text-stone-100 text-xs tracking-wider font-light",
                            )
                        ),
                        class_name="space-y-3",
                    ),
                ),
                rx.el.div(
                    rx.el.h4(
                        "Newsletter",
                        class_name="text-[10px] tracking-[0.3em] uppercase text-amber-200/70 mb-5 font-light",
                    ),
                    rx.el.p(
                        "Receive private invitations and editorial previews.",
                        class_name="text-xs text-stone-400 font-light mb-4 leading-relaxed",
                    ),
                    rx.el.div(
                        rx.el.input(
                            placeholder="Email address",
                            class_name="flex-1 bg-transparent border-b border-stone-700 px-0 py-2 text-xs text-stone-100 placeholder-stone-500 focus:outline-none focus:border-amber-200 font-light",
                        ),
                        rx.el.button(
                            rx.icon("arrow-right", size=14),
                            class_name="text-stone-100 hover:text-amber-200 ml-3",
                        ),
                        class_name="flex items-center",
                    ),
                ),
                class_name="grid grid-cols-2 md:grid-cols-5 gap-10 md:gap-12",
            ),
            rx.el.div(
                rx.el.p(
                    "© 2025 Lumeria Atelier · All rights reserved",
                    class_name="text-[10px] tracking-[0.2em] uppercase text-stone-500 font-light",
                ),
                rx.el.div(
                    rx.el.a(
                        rx.icon("inbox", size=14),
                        href="#",
                        class_name="text-stone-500 hover:text-amber-200",
                    ),
                    rx.el.a(
                        rx.icon("wifi", size=14),
                        href="#",
                        class_name="text-stone-500 hover:text-amber-200",
                    ),
                    rx.el.a(
                        rx.icon("video", size=14),
                        href="#",
                        class_name="text-stone-500 hover:text-amber-200",
                    ),
                    class_name="flex gap-5",
                ),
                class_name="flex flex-col md:flex-row justify-between items-center gap-4 pt-10 mt-16 border-t border-stone-800/50",
            ),
            class_name="max-w-[1600px] mx-auto px-5 md:px-12 py-16 md:py-20",
        ),
        class_name="bg-black border-t border-stone-800/50",
    )