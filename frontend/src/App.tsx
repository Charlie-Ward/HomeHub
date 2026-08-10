import DashboardLayout from "./layouts/DashboardLayout";
import Home from "./pages/Home";
import Footer from "./components/footer";


function App(){

    return (
        <div>
            <DashboardLayout>

                <Home/>

            </DashboardLayout>
            <Footer/>
        </div>

    )

}


export default App;