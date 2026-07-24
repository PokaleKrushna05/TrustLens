export default function StatsCards({ product }) {

  if (!product) return null;

  const positive = product.reviews.filter(
    r => r.sentiment === "POSITIVE"
  ).length;

  const negative = product.reviews.length - positive;

  const fake = product.reviews.filter(
    r => r.is_fake
  ).length;

  return (

    <div className="grid grid-cols-2 md:grid-cols-4 gap-5 mt-6">

      <div className="bg-green-100 rounded-xl p-5">

        <h3 className="text-lg font-bold">
          Positive
        </h3>

        <p className="text-3xl">
          {positive}
        </p>

      </div>

      <div className="bg-red-100 rounded-xl p-5">

        <h3 className="text-lg font-bold">
          Negative
        </h3>

        <p className="text-3xl">
          {negative}
        </p>

      </div>

      <div className="bg-yellow-100 rounded-xl p-5">

        <h3 className="text-lg font-bold">
          Fake Reviews
        </h3>

        <p className="text-3xl">
          {fake}
        </p>

      </div>

      <div className="bg-blue-100 rounded-xl p-5">

        <h3 className="text-lg font-bold">
          Rating
        </h3>

        <p className="text-3xl">
          ⭐ {product.rating}
        </p>

      </div>

    </div>

  );

}