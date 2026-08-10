import {
    useEffect,
    useState
} from "react";

import {
    getWeather,
} from "../../services/weather";

import type {
    Weather as WeatherType
} from "../../services/weather";

import WidgetCard from "../WidgetCard";
import AnimatedWidget from "../AnimatedWidget";

import {getWeatherIcon, getWeatherType} from "../../utils/weather";

export default function Weather(){


    const [weather,setWeather] = useState<WeatherType|null>(null);


    useEffect(()=>{getWeather().then(setWeather);},[]);



    if(!weather){
        return <div>
            Loading...
        </div>
    }

    return ( 
        <AnimatedWidget>
            <WidgetCard title="Weather">
                <div className="flex items-center text-center gap-6">
                    <div className="text-[clamp(3rem,6vw,5rem)]">
                        {getWeatherIcon(weather.weather_code)}
                    </div>

                    <div>
                        <h2 className="text-[clamp(3rem,6vw,5rem)] font-bold">
                            {weather.temperature}°C
                        </h2>

                        <p className="text-white/60">
                            {getWeatherType(weather.weather_code)}
                        </p>

                        <p className="text-white/60">
                            Humidity: {weather.humidity}%
                        </p>

                        <p className="text-white/60">
                            Chance of Rain: {weather.precipitation_probability}%
                        </p>
                    </div>
                </div>
            </WidgetCard>
        </AnimatedWidget>
    )
}