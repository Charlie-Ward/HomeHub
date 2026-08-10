import {useEffect, useState} from "react";

export default function Clock(){
    const [date,setDate]=useState(
        new Date()
    );

    useEffect(()=>{
        const timer=setInterval(
            ()=>setDate(new Date()),
            1000
        );

    return ()=>clearInterval(timer);
    },[]);


    return (

        <div className="text-center">
            <h1 className="text-[clamp(4rem,10vw,7rem)] tracking-tight font-bold">
                {date.toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"})}
            </h1>

            <p className="text-2xl text-white/60">
                {date.toLocaleDateString([],{weekday:"long",day:"numeric",month:"long"})}
            </p>
        </div>
        )
}