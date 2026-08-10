import type { ReactNode } from "react";
import {motion} from "framer-motion";


interface Props {
    children:ReactNode;
}


export default function AnimatedWidget(
    {
        children
    }:Props
){
    return (
        <motion.div
            initial={{
                opacity:0,
                y:20
            }}
            animate={{
                opacity:1,
                y:0
            }}
            transition={{
                duration:0.5
            }}
            className="h-full">

            {children}


        </motion.div>

    )

}