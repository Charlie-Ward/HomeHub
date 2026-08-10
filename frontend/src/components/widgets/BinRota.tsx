import AnimatedWidget from "../AnimatedWidget";
import WidgetCard from "../WidgetCard";

import {
    useEffect,
    useState
} from "react";

import type {
    BinSchedule
} from "../../services/bins";

import {
    getBinSchedule
} from "../../services/bins";

import {
    BIN_META
} from "../../utils/bins";


export default function BinRota() {

    const [schedule, setSchedule] =
        useState<BinSchedule | null>(null);

    const [error, setError] =
        useState(false);


    useEffect(() => {

        getBinSchedule()
            .then(data => {
                console.log(
                    "Bin schedule:",
                    data
                );

                setSchedule(data);
            })
            .catch(error => {
                console.error(
                    "Failed to load bin schedule:",
                    error
                );

                setError(true);
            });

    }, []);


    if (error) {
        return (
            <AnimatedWidget>
                <WidgetCard title="Bin Rota">
                    <p className="text-white/60">
                        Bin rota unavailable
                    </p>
                </WidgetCard>
            </AnimatedWidget>
        );
    }


    if (!schedule) {
        return (
            <AnimatedWidget>
                <WidgetCard title="Bin Rota">
                    <p className="text-white/60">
                        Loading...
                    </p>
                </WidgetCard>
            </AnimatedWidget>
        );
    }


    const nextCollection =
        schedule.collections[0];


    const collectionDate =
        new Date(
            nextCollection.date
            + "T12:00:00"
        );


    const formattedDate =
        collectionDate.toLocaleDateString(
            "en-GB",
            {
                day: "numeric",
                month: "long",
            }
        );


    return (
        <AnimatedWidget>
            <WidgetCard title="Bin Rota">

                <div className="flex flex-col gap-5">

                    <div>

                        <h2
                            className="
                                text-[clamp(2.5rem,5vw,4.5rem)]
                                font-bold
                                leading-none
                            "
                        >
                            {nextCollection.day}
                        </h2>

                        <p
                            className="
                                mt-2
                                text-[clamp(1.1rem,2vw,1.5rem)]
                                text-white/60
                            "
                        >
                            {formattedDate}
                        </p>

                    </div>


                    <div
                        className="
                            flex
                            flex-wrap
                            gap-3
                        "
                    >

                        {
                            nextCollection.bins.map(
                                bin => {

                                    const meta =
                                        BIN_META[
                                            bin as keyof typeof BIN_META
                                        ];

                                    return (
                                        <div
                                            key={bin}
                                            className="
                                                flex
                                                items-center
                                                gap-3
                                                rounded-2xl
                                                bg-white/5
                                                px-4
                                                py-3
                                            "
                                        >

                                            <span
                                                className="
                                                    text-[clamp(1.8rem,3vw,2.5rem)]
                                                "
                                            >
                                                {meta.icon}
                                            </span>

                                            <span
                                                className="
                                                    text-[clamp(1rem,1.8vw,1.3rem)]
                                                    font-medium
                                                "
                                            >
                                                {meta.label}
                                            </span>

                                        </div>
                                    );
                                }
                            )
                        }

                    </div>

                </div>

            </WidgetCard>
        </AnimatedWidget>
    );
}