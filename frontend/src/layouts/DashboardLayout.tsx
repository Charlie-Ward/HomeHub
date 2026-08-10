import type { ReactNode } from "react";


interface Props{

    children:ReactNode;

}


export default function DashboardLayout(
    {
        children
    }:Props
){

    return (

        <main
        className="
        min-h-screen
        bg-gradient-to-br
        from-zinc-950
        via-black
        to-zinc-900
        text-white
        p-6
        overflow-hidden
        select-none
        "
        >

            {children}

        </main>

    )

}