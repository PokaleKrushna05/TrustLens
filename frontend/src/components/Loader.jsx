import { ClipLoader } from "react-spinners";

export default function Loader() {

    return (

        <div className="flex justify-center mt-10">

            <ClipLoader
                size={60}
                color="#2563eb"
            />

        </div>

    );

}