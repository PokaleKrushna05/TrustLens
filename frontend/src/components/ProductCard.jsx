export default function ProductCard({ product }) {

  if (!product) return null;

  return (

    <div className="bg-white rounded-xl shadow-md p-6 mt-6">

      <div className="grid md:grid-cols-2 gap-6">

        <div className="flex justify-center">

          <img
            src={product.image}
            alt={product.product_name}
            className="w-72 object-contain"
          />

        </div>

        <div>

          <h2 className="text-2xl font-bold mb-4">
            {product.product_name}
          </h2>

          <p className="mb-2">
            <strong>Brand:</strong> {product.brand}
          </p>

          <p className="mb-2">
            <strong>Price:</strong> ₹{product.price}
          </p>

          <p className="mb-2">
            <strong>Rating:</strong> ⭐ {product.rating}
          </p>

          <p className="mb-2">
            <strong>Total Ratings:</strong> {product.total_ratings}
          </p>

          <p className="mb-2">
            <strong>Total Reviews:</strong> {product.review_count}
          </p>

        </div>

      </div>

    </div>

  );
}