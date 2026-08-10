import Clock from "../components/widgets/Clock";
import BinRota from "../components/widgets/BinRota";
import Weather from "../components/widgets/Weather";

export default function Home() {
    return (
        <div className="h-screen grid grid-rows-[20%_80%] gap-6 p-6 overflow-hidden">
            <div className="flex items-center justify-center">
                <Clock />
            </div>

            <div className="grid grid-cols-2 gap-6 min-h-0">
                <BinRota />
                <Weather />
            </div>
        </div>
    );
}