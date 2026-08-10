import type { ReactNode } from "react";


interface Props {

    title:string;

    children:ReactNode;

}


export default function WidgetCard(
    {
        title,
        children
    }:Props
){

    return (

        <section
        className="
        bg-white/10
        backdrop-blur-xl
        border
        border-white/10
        rounded-3xl
        p-6
        shadow-2xl
        h-full
        flex
        flex-col
        transition-all
        duration-300
        hover:scale-105
        active:scale-95
        "
        >

            <h2
            className="
            text-xl
            font-semibold
            mb-4
            text-zinc-300
            "
            >

                {title}

            </h2>


            {children}


        </section>

    )

}