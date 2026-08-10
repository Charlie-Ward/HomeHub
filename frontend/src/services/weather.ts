import api from "./api";


export interface Weather {

    temperature:number;

    feels_like:number;

    humidity:number;

    wind_speed:number;

    weather_code:number;

    precipitation_probability:number;

}


export async function getWeather(){

    const response =
    await api.get<Weather>(
        "/weather/current"
    );


    return response.data;

}