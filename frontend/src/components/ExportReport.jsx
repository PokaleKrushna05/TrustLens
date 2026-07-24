import jsPDF from "jspdf";
import html2canvas from "html2canvas";

export default function ExportReport() {

  const exportPDF = async () => {

    const input = document.getElementById("report");

    const canvas = await html2canvas(input);

    const imgData = canvas.toDataURL("image/png");

    const pdf = new jsPDF("p", "mm", "a4");

    const width = 190;

    const height = canvas.height * width / canvas.width;

    pdf.addImage(imgData, "PNG", 10, 10, width, height);

    pdf.save("TrustLens_Report.pdf");

  };

  return (

    <button
      onClick={exportPDF}
      className="bg-red-600 hover:bg-red-700 text-white px-6 py-3 rounded-lg font-semibold"
    >
      Download PDF Report
    </button>

  );

}