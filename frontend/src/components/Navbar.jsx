import { FaShieldAlt } from "react-icons/fa";

export default function Navbar() {
  return (
    <nav className="bg-blue-700 text-white shadow-lg">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">

        <div className="flex items-center gap-3">

          <FaShieldAlt size={28} />

          <div>

            <h1 className="text-2xl font-bold">
              TrustLens
            </h1>

            <p className="text-sm text-blue-100">
              AI Product Authenticity Platform
            </p>

          </div>

        </div>

      </div>
    </nav>
  );
}