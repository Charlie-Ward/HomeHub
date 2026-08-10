import WidgetCard from "../WidgetCard";
import AnimationedWidget from "../AnimatedWidget";


export default function Calendar(){

    return (
        <AnimationedWidget>
            <WidgetCard title="Calendar">


                <div
                className="
                flex-1
                space-y-4
                "
                >

                    <div
                    className="
                    bg-zinc-800
                    rounded-xl
                    p-4
                    "
                    >

                        <p className="text-zinc-400">
                        Today
                        </p>

                        <p className="text-xl">
                        No events
                        </p>

                    </div>


                    <div
                    className="
                    bg-zinc-800
                    rounded-xl
                    p-4
                    "
                    >

                        <p className="text-zinc-400">
                        Tomorrow
                        </p>

                        <p className="text-xl">
                        No events
                        </p>

                    </div>


                </div>


            </WidgetCard>
        </AnimationedWidget>
    )

}