export function getWeatherIcon(
    code:number
){

    if(code === 0){

        return "☀️";

    }


    if(code <= 3){

        return "☁️";

    }


    if(code >= 60){

        return "🌧️";

    }


    return "🌡️";

}

export function getWeatherType(
    code:number
){

    if(code === 0){

        return "NEED TO IMPLEMENT";

    }


    if(code <= 3){

        return "NEED TO IMPLEMENT";

    }


    if(code >= 60){

        return "NEED TO IMPLEMENT";

    }


    return "🌡️";

}