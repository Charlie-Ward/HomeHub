import api from "./api";


export interface BinCollection {
    date: string;
    day: string;
    bins: string[];
}


export interface BinSchedule {
    collections: BinCollection[];
}


export async function getBinSchedule():
    Promise<BinSchedule> {

    const response = await api.get<BinSchedule>(
        "/bins"
    );

    return response.data;
}