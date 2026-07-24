import { useState } from "react";

import api from "../services/api";

import Navbar from "../components/Navbar";
import SearchBar from "../components/SearchBar";
import ProductCard from "../components/ProductCard";
import TrustScoreCard from "../components/TrustScoreCard";
import SummaryCard from "../components/SummaryCard";
import StatsCards from "../components/StatsCards";
import ReviewList from "../components/ReviewList";
import AnalyticsChart from "../components/AnalyticsChart";
import FakeReviewChart from "../components/FakeReviewChart";
import RatingChart from "../components/RatingChart";

import Loader from "../components/Loader";
import ExportReport from "../components/ExportReport";

export default function Home() {

    const [product, setProduct] = useState(null);
    const [loading, setLoading] = useState(false);

    const analyze = async (url) => {

        if (!url) return;

        setLoading(true);

        try {

            const response = await api.post("/analyze", {
                url
            });

            setProduct(response.data);

        } catch (err) {

            console.log(err);
            alert("Analysis Failed");

        } finally {

            setLoading(false);

        }

    };

    return (

        <div className="min-h-screen bg-gray-100">

            <Navbar />

            <div className="max-w-7xl mx-auto p-6">

                <SearchBar
                    onAnalyze={analyze}
                    loading={loading}
                />

                {loading && (
                    <Loader />
                )}

                {!loading && product && (

                    <>

                        <div id="report">

                            <ProductCard
                                product={product}
                            />

                            <div className="grid md:grid-cols-3 gap-6 mt-6">

                                <TrustScoreCard
                                    score={product.trust_score}
                                />

                                <div className="md:col-span-2">

                                    <SummaryCard
                                        summary={product.summary}
                                    />

                                </div>

                            </div>

                            <StatsCards
                                product={product}
                            />

                            <ReviewList
                                reviews={product.reviews}
                            />

                            <AnalyticsChart
                                reviews={product.reviews}
                            />

                            <div className="grid md:grid-cols-2 gap-6 mt-8">

                                <FakeReviewChart
                                    reviews={product.reviews}
                                />

                                <RatingChart
                                    reviews={product.reviews}
                                />

                            </div>

                        </div>

                        <div className="flex justify-center mt-8 mb-8">

                            <ExportReport />

                        </div>

                    </>

                )}

            </div>

        </div>

    );

}