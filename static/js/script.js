document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.analysis-player').forEach((player) => {
        const dataElement = player.querySelector('.analysis-graph-data');
        if (!dataElement) return;

        let graph;
        try {
            graph = JSON.parse(dataElement.textContent);
        } catch (error) {
            console.error('Could not read analysis graph data.', error);
            return;
        }

        drawAnalysisChart(player.querySelector('.xy-chart'), graph.x, graph.y, 'x', 'y');
        drawAnalysisChart(player.querySelector('.tx-chart'), graph.t, graph.x, 't', 'x');
    });
});

function drawAnalysisChart(canvas, horizontalValues, verticalValues, horizontalLabel, verticalLabel) {
    if (!canvas || !Array.isArray(horizontalValues) || !Array.isArray(verticalValues)) return;

    const points = horizontalValues
        .map((x, index) => ({ x: Number(x), y: Number(verticalValues[index]) }))
        .filter((point) => Number.isFinite(point.x) && Number.isFinite(point.y));
    if (!points.length) return;

    const context = canvas.getContext('2d');
    const purple = '#7046a5';
    const draw = () => {
        const bounds = canvas.getBoundingClientRect();
        if (!bounds.width) return;
        const ratio = window.devicePixelRatio || 1;
        canvas.width = Math.round(bounds.width * ratio);
        canvas.height = Math.round(300 * ratio);
        context.setTransform(ratio, 0, 0, ratio, 0, 0);
        context.clearRect(0, 0, bounds.width, 300);

        const padding = { top: 16, right: 18, bottom: 38, left: 52 };
        const width = bounds.width - padding.left - padding.right;
        const height = 300 - padding.top - padding.bottom;
        let minX = Math.min(...points.map((point) => point.x));
        let maxX = Math.max(...points.map((point) => point.x));
        let minY = Math.min(...points.map((point) => point.y));
        let maxY = Math.max(...points.map((point) => point.y));
        if (minX === maxX) { minX -= 1; maxX += 1; }
        if (minY === maxY) { minY -= 1; maxY += 1; }

        const mapX = (value) => padding.left + ((value - minX) / (maxX - minX)) * width;
        const mapY = (value) => padding.top + height - ((value - minY) / (maxY - minY)) * height;

        context.font = '12px sans-serif';
        context.strokeStyle = '#e9e2f1';
        context.fillStyle = '#6f6679';
        context.lineWidth = 1;
        for (let tick = 0; tick <= 4; tick += 1) {
            const y = padding.top + (height * tick) / 4;
            const value = maxY - ((maxY - minY) * tick) / 4;
            context.beginPath();
            context.moveTo(padding.left, y);
            context.lineTo(padding.left + width, y);
            context.stroke();
            context.fillText(formatTick(value), 4, y + 4);
        }

        context.strokeStyle = purple;
        context.fillStyle = purple;
        context.lineWidth = 2.5;
        context.lineJoin = 'round';
        context.beginPath();
        points.forEach((point, index) => {
            const x = mapX(point.x);
            const y = mapY(point.y);
            if (index === 0) context.moveTo(x, y);
            else context.lineTo(x, y);
        });
        context.stroke();

        context.textAlign = 'center';
        context.fillStyle = '#6f6679';
        context.fillText(formatTick(minX), padding.left, 300 - 17);
        context.fillText(formatTick(maxX), padding.left + width, 300 - 17);
        context.fillStyle = purple;
        context.fillText(`${horizontalLabel} →`, padding.left + width / 2, 300 - 2);
        context.save();
        context.translate(13, padding.top + height / 2);
        context.rotate(-Math.PI / 2);
        context.fillText(`${verticalLabel} →`, 0, 0);
        context.restore();
    };

    draw();
    if ('ResizeObserver' in window) new ResizeObserver(draw).observe(canvas);
    else window.addEventListener('resize', draw);
}

function formatTick(value) {
    return Number(value.toPrecision(4)).toString();
}
