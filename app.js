// Tab switching functionality
document.querySelectorAll('.tab-button').forEach(button => {
    button.addEventListener('click', () => {
        const tabName = button.dataset.tab;

        // Remove active class from all tabs and buttons
        document.querySelectorAll('.tab-button').forEach(btn => btn.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));

        // Add active class to clicked button and corresponding content
        button.classList.add('active');
        document.getElementById(tabName).classList.add('active');
    });
});

// ==================== SEQUENCES ====================

const sequenceCanvas = document.getElementById('sequenceCanvas');
const seqCtx = sequenceCanvas.getContext('2d');

// Set canvas resolution
function setCanvasSize(canvas) {
    const rect = canvas.getBoundingClientRect();
    canvas.width = rect.width * 2;
    canvas.height = rect.height * 2;
    canvas.getContext('2d').scale(2, 2);
}

setCanvasSize(sequenceCanvas);

// Sequence type selector
document.getElementById('sequenceType').addEventListener('change', function() {
    const type = this.value;

    // Hide all parameter groups
    document.querySelectorAll('.param-group').forEach(group => {
        group.style.display = 'none';
    });

    // Show relevant parameter group
    if (type === 'arithmetic') {
        document.getElementById('arithmeticParams').style.display = 'block';
    } else if (type === 'geometric') {
        document.getElementById('geometricParams').style.display = 'block';
    } else if (type === 'power') {
        document.getElementById('powerParams').style.display = 'block';
    } else if (type === 'custom') {
        document.getElementById('customParams').style.display = 'block';
    }

    updateSequenceVisualization();
});

// Calculate sequence term based on type
function getSequenceTerm(n, type, params) {
    switch(type) {
        case 'arithmetic':
            return params.a1 + (n - 1) * params.d;
        case 'geometric':
            return params.a1 * Math.pow(params.r, n - 1);
        case 'harmonic':
            return 1 / n;
        case 'factorial':
            let fact = 1;
            for (let i = 2; i <= n; i++) fact *= i;
            return 1 / fact;
        case 'alternating':
            return Math.pow(-1, n) / n;
        case 'power':
            return params.a * Math.pow(n, params.p);
        case 'custom':
            try {
                // Simple eval with n variable
                const n_val = n;
                return eval(params.formula.replace(/\^/g, '**'));
            } catch(e) {
                return 0;
            }
        default:
            return 0;
    }
}

// Get sequence formula display
function getSequenceFormula(type, params) {
    switch(type) {
        case 'arithmetic':
            return `aₙ = ${params.a1} + (n-1)×${params.d} = ${params.a1 + (params.d >= 0 ? '+' : '')}${params.d}n${params.a1 - params.d >= 0 ? '+' : ''}${params.a1 - params.d}`;
        case 'geometric':
            return `aₙ = ${params.a1} × ${params.r}^(n-1)`;
        case 'harmonic':
            return 'aₙ = 1/n';
        case 'factorial':
            return 'aₙ = 1/n!';
        case 'alternating':
            return 'aₙ = (-1)ⁿ/n';
        case 'power':
            return `aₙ = ${params.a}n^${params.p}`;
        case 'custom':
            return `aₙ = ${params.formula}`;
        default:
            return '';
    }
}

// Get convergence information
function getConvergenceInfo(type, params) {
    let status = '';
    let className = '';

    switch(type) {
        case 'arithmetic':
            if (params.d === 0) {
                status = `Converges to ${params.a1}`;
                className = 'convergent';
            } else {
                status = 'Diverges to ±∞';
                className = 'divergent';
            }
            break;
        case 'geometric':
            if (Math.abs(params.r) < 1) {
                status = `Converges to 0 (|r| = ${Math.abs(params.r)} < 1)`;
                className = 'convergent';
            } else if (Math.abs(params.r) === 1) {
                status = `Does not converge (|r| = 1)`;
                className = 'divergent';
            } else {
                status = `Diverges to ±∞ (|r| = ${Math.abs(params.r)} > 1)`;
                className = 'divergent';
            }
            break;
        case 'harmonic':
            status = 'Converges to 0';
            className = 'convergent';
            break;
        case 'factorial':
            status = 'Converges to 0 (very rapidly)';
            className = 'convergent';
            break;
        case 'alternating':
            status = 'Converges to 0 (oscillates)';
            className = 'convergent';
            break;
        case 'power':
            if (params.p > 0) {
                status = 'Diverges to +∞';
                className = 'divergent';
            } else if (params.p < 0) {
                status = 'Converges to 0';
                className = 'convergent';
            } else {
                status = `Converges to ${params.a}`;
                className = 'convergent';
            }
            break;
        case 'custom':
            status = 'Convergence depends on formula';
            className = 'conditional';
            break;
    }

    return { status, className };
}

// Update sequence visualization
function updateSequenceVisualization() {
    const type = document.getElementById('sequenceType').value;
    const numTerms = parseInt(document.getElementById('numTerms').value);

    // Get parameters based on type
    let params = {};
    if (type === 'arithmetic') {
        params.a1 = parseFloat(document.getElementById('a1_arith').value);
        params.d = parseFloat(document.getElementById('d_arith').value);
    } else if (type === 'geometric') {
        params.a1 = parseFloat(document.getElementById('a1_geom').value);
        params.r = parseFloat(document.getElementById('r_geom').value);
    } else if (type === 'power') {
        params.a = parseFloat(document.getElementById('a_power').value);
        params.p = parseFloat(document.getElementById('p_power').value);
    } else if (type === 'custom') {
        params.formula = document.getElementById('customFormula').value;
    }

    // Calculate sequence terms
    const terms = [];
    for (let n = 1; n <= numTerms; n++) {
        const value = getSequenceTerm(n, type, params);
        terms.push({ n, value });
    }

    // Update formula display
    document.getElementById('sequenceFormula').textContent = getSequenceFormula(type, params);

    // Update convergence info
    const convergenceInfo = getConvergenceInfo(type, params);
    const convergenceEl = document.getElementById('convergenceInfo');
    convergenceEl.textContent = convergenceInfo.status;
    convergenceEl.className = `convergence-info ${convergenceInfo.className}`;

    // Update terms list (first 10)
    const termsList = document.getElementById('termsList');
    let termsHTML = '';
    for (let i = 0; i < Math.min(10, terms.length); i++) {
        termsHTML += `a${terms[i].n} = ${terms[i].value.toFixed(6)}<br>`;
    }
    termsList.innerHTML = termsHTML;

    // Draw visualization
    drawSequence(terms, type);
}

// Draw sequence on canvas
function drawSequence(terms, type) {
    const canvas = sequenceCanvas;
    const ctx = seqCtx;
    const width = canvas.width / 2;
    const height = canvas.height / 2;

    // Clear canvas
    ctx.clearRect(0, 0, width, height);

    // Set up margins
    const margin = { top: 40, right: 40, bottom: 60, left: 80 };
    const plotWidth = width - margin.left - margin.right;
    const plotHeight = height - margin.top - margin.bottom;

    // Find min and max values for scaling
    const values = terms.map(t => t.value);
    const minValue = Math.min(...values, 0);
    const maxValue = Math.max(...values);
    const valueRange = maxValue - minValue || 1;

    // Scaling functions
    const scaleX = (n) => margin.left + ((n - 1) / (terms.length - 1)) * plotWidth;
    const scaleY = (value) => margin.top + plotHeight - ((value - minValue) / valueRange) * plotHeight;

    // Draw axes
    ctx.strokeStyle = '#333';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(margin.left, margin.top);
    ctx.lineTo(margin.left, height - margin.bottom);
    ctx.lineTo(width - margin.right, height - margin.bottom);
    ctx.stroke();

    // Draw y-axis label
    ctx.fillStyle = '#333';
    ctx.font = '14px Arial';
    ctx.textAlign = 'center';
    ctx.save();
    ctx.translate(20, height / 2);
    ctx.rotate(-Math.PI / 2);
    ctx.fillText('aₙ', 0, 0);
    ctx.restore();

    // Draw x-axis label
    ctx.fillText('n', width / 2, height - 10);

    // Draw grid lines and y-axis labels
    ctx.strokeStyle = '#e0e0e0';
    ctx.lineWidth = 1;
    const numYTicks = 5;
    for (let i = 0; i <= numYTicks; i++) {
        const value = minValue + (valueRange * i / numYTicks);
        const y = scaleY(value);

        ctx.beginPath();
        ctx.moveTo(margin.left, y);
        ctx.lineTo(width - margin.right, y);
        ctx.stroke();

        ctx.fillStyle = '#666';
        ctx.font = '12px Arial';
        ctx.textAlign = 'right';
        ctx.fillText(value.toFixed(2), margin.left - 10, y + 4);
    }

    // Draw x-axis ticks
    const tickInterval = Math.max(1, Math.floor(terms.length / 10));
    for (let i = 0; i < terms.length; i += tickInterval) {
        const x = scaleX(terms[i].n);
        ctx.fillStyle = '#666';
        ctx.font = '12px Arial';
        ctx.textAlign = 'center';
        ctx.fillText(terms[i].n, x, height - margin.bottom + 20);
    }

    // Draw sequence points
    ctx.fillStyle = '#667eea';
    terms.forEach(term => {
        const x = scaleX(term.n);
        const y = scaleY(term.value);

        // Draw vertical line from x-axis
        ctx.strokeStyle = '#667eea40';
        ctx.lineWidth = 1;
        ctx.beginPath();
        ctx.moveTo(x, height - margin.bottom);
        ctx.lineTo(x, y);
        ctx.stroke();

        // Draw point
        ctx.beginPath();
        ctx.arc(x, y, 5, 0, Math.PI * 2);
        ctx.fill();
    });

    // Draw connecting line (optional, for visualization)
    if (terms.length > 1) {
        ctx.strokeStyle = '#667eea60';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(scaleX(terms[0].n), scaleY(terms[0].value));
        for (let i = 1; i < terms.length; i++) {
            ctx.lineTo(scaleX(terms[i].n), scaleY(terms[i].value));
        }
        ctx.stroke();
    }

    // Draw zero line if in range
    if (minValue <= 0 && maxValue >= 0) {
        ctx.strokeStyle = '#ff0000';
        ctx.lineWidth = 1;
        ctx.setLineDash([5, 5]);
        ctx.beginPath();
        const zeroY = scaleY(0);
        ctx.moveTo(margin.left, zeroY);
        ctx.lineTo(width - margin.right, zeroY);
        ctx.stroke();
        ctx.setLineDash([]);
    }

    // Update legend
    document.getElementById('sequenceLegend').innerHTML =
        `<span style="color: #667eea;">●</span> Sequence terms |
         <span style="color: #667eea60;">—</span> Connecting line |
         <span style="color: #ff0000;">- - -</span> Zero line`;
}

// Update button listener
document.getElementById('updateSequence').addEventListener('click', updateSequenceVisualization);

// Also update on parameter change
document.querySelectorAll('#sequences input').forEach(input => {
    input.addEventListener('input', () => {
        // Auto-update after a short delay
        clearTimeout(window.sequenceUpdateTimeout);
        window.sequenceUpdateTimeout = setTimeout(updateSequenceVisualization, 500);
    });
});

// ==================== SERIES ====================

const seriesCanvas = document.getElementById('seriesCanvas');
const seriesCtx = seriesCanvas.getContext('2d');
setCanvasSize(seriesCanvas);

// Series type selector
document.getElementById('seriesType').addEventListener('change', function() {
    const type = this.value;

    // Hide all parameter groups
    document.querySelectorAll('#series .param-group').forEach(group => {
        group.style.display = 'none';
    });

    // Show relevant parameter group
    if (type === 'geometric') {
        document.getElementById('geometricSeriesParams').style.display = 'block';
    } else if (type === 'p-series') {
        document.getElementById('pSeriesParams').style.display = 'block';
    }

    updateSeriesVisualization();
});

// Calculate series term based on type
function getSeriesTerm(n, type, params) {
    switch(type) {
        case 'geometric':
            return params.a * Math.pow(params.r, n - 1);
        case 'p-series':
            return 1 / Math.pow(n, params.p);
        case 'harmonic':
            return 1 / n;
        case 'alternating-harmonic':
            return Math.pow(-1, n + 1) / n;
        case 'telescoping':
            // Example: 1/(n(n+1)) = 1/n - 1/(n+1)
            return 1 / (n * (n + 1));
        case 'power':
            return Math.pow(params.x || 0.5, n) / factorial(n);
        default:
            return 0;
    }
}

function factorial(n) {
    if (n <= 1) return 1;
    let result = 1;
    for (let i = 2; i <= n; i++) result *= i;
    return result;
}

// Get series formula display
function getSeriesFormula(type, params) {
    switch(type) {
        case 'geometric':
            return `∑(n=1 to ∞) ${params.a} × ${params.r}^(n-1)`;
        case 'p-series':
            return `∑(n=1 to ∞) 1/n^${params.p}`;
        case 'harmonic':
            return '∑(n=1 to ∞) 1/n';
        case 'alternating-harmonic':
            return '∑(n=1 to ∞) (-1)^(n+1)/n';
        case 'telescoping':
            return '∑(n=1 to ∞) 1/(n(n+1))';
        case 'power':
            return '∑(n=0 to ∞) x^n/n!';
        default:
            return '';
    }
}

// Get series convergence information
function getSeriesConvergenceInfo(type, params) {
    let status = '';
    let className = '';
    let sum = null;

    switch(type) {
        case 'geometric':
            if (Math.abs(params.r) < 1) {
                status = `Converges (|r| = ${Math.abs(params.r)} < 1)`;
                className = 'convergent';
                sum = params.a / (1 - params.r);
            } else {
                status = `Diverges (|r| = ${Math.abs(params.r)} ≥ 1)`;
                className = 'divergent';
            }
            break;
        case 'p-series':
            if (params.p > 1) {
                status = `Converges (p = ${params.p} > 1)`;
                className = 'convergent';
            } else {
                status = `Diverges (p = ${params.p} ≤ 1)`;
                className = 'divergent';
            }
            break;
        case 'harmonic':
            status = 'Diverges (p-series with p = 1)';
            className = 'divergent';
            break;
        case 'alternating-harmonic':
            status = 'Converges to ln(2) ≈ 0.693 (Alternating Series Test)';
            className = 'convergent';
            sum = Math.log(2);
            break;
        case 'telescoping':
            status = 'Converges to 1 (telescoping cancellation)';
            className = 'convergent';
            sum = 1;
            break;
        case 'power':
            status = 'Converges to e^x for all x';
            className = 'convergent';
            break;
    }

    return { status, className, sum };
}

// Update series visualization
function updateSeriesVisualization() {
    const type = document.getElementById('seriesType').value;
    const numPartialSums = parseInt(document.getElementById('numPartialSums').value);

    // Get parameters based on type
    let params = {};
    if (type === 'geometric') {
        params.a = parseFloat(document.getElementById('a_series_geom').value);
        params.r = parseFloat(document.getElementById('r_series_geom').value);
    } else if (type === 'p-series') {
        params.p = parseFloat(document.getElementById('p_series').value);
    }

    // Calculate partial sums
    const partialSums = [];
    let sum = 0;
    for (let n = 1; n <= numPartialSums; n++) {
        const term = getSeriesTerm(n, type, params);
        sum += term;
        partialSums.push({ n, value: sum, term });
    }

    // Update formula display
    document.getElementById('seriesFormula').textContent = getSeriesFormula(type, params);

    // Update convergence info
    const convergenceInfo = getSeriesConvergenceInfo(type, params);
    const convergenceEl = document.getElementById('seriesConvergenceInfo');
    convergenceEl.textContent = convergenceInfo.status;
    convergenceEl.className = `convergence-info ${convergenceInfo.className}`;

    // Update sum info
    const sumInfoEl = document.getElementById('seriesSumInfo');
    if (convergenceInfo.sum !== null) {
        sumInfoEl.textContent = `Sum = ${convergenceInfo.sum.toFixed(6)} | S${numPartialSums} = ${partialSums[partialSums.length - 1].value.toFixed(6)}`;
        sumInfoEl.style.display = 'block';
    } else {
        sumInfoEl.style.display = 'none';
    }

    // Update partial sums list (last 10)
    const partialSumsList = document.getElementById('partialSumsList');
    let sumsHTML = '';
    const start = Math.max(0, partialSums.length - 10);
    for (let i = start; i < partialSums.length; i++) {
        sumsHTML += `S${partialSums[i].n} = ${partialSums[i].value.toFixed(6)}<br>`;
    }
    partialSumsList.innerHTML = sumsHTML;

    // Draw visualization
    drawSeries(partialSums, convergenceInfo.sum, type);
}

// Draw series on canvas
function drawSeries(partialSums, theoreticalSum, type) {
    const canvas = seriesCanvas;
    const ctx = seriesCtx;
    const width = canvas.width / 2;
    const height = canvas.height / 2;

    // Clear canvas
    ctx.clearRect(0, 0, width, height);

    // Set up margins
    const margin = { top: 40, right: 40, bottom: 60, left: 80 };
    const plotWidth = width - margin.left - margin.right;
    const plotHeight = height - margin.top - margin.bottom;

    // Find min and max values for scaling
    const values = partialSums.map(s => s.value);
    let minValue = Math.min(...values, 0);
    let maxValue = Math.max(...values);

    // Include theoretical sum in range if available
    if (theoreticalSum !== null && theoreticalSum !== undefined) {
        minValue = Math.min(minValue, theoreticalSum);
        maxValue = Math.max(maxValue, theoreticalSum);
    }

    const valueRange = maxValue - minValue || 1;

    // Scaling functions
    const scaleX = (n) => margin.left + ((n - 1) / (partialSums.length - 1)) * plotWidth;
    const scaleY = (value) => margin.top + plotHeight - ((value - minValue) / valueRange) * plotHeight;

    // Draw axes
    ctx.strokeStyle = '#333';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(margin.left, margin.top);
    ctx.lineTo(margin.left, height - margin.bottom);
    ctx.lineTo(width - margin.right, height - margin.bottom);
    ctx.stroke();

    // Draw y-axis label
    ctx.fillStyle = '#333';
    ctx.font = '14px Arial';
    ctx.textAlign = 'center';
    ctx.save();
    ctx.translate(20, height / 2);
    ctx.rotate(-Math.PI / 2);
    ctx.fillText('Sₙ (Partial Sum)', 0, 0);
    ctx.restore();

    // Draw x-axis label
    ctx.fillText('n', width / 2, height - 10);

    // Draw grid lines and y-axis labels
    ctx.strokeStyle = '#e0e0e0';
    ctx.lineWidth = 1;
    const numYTicks = 5;
    for (let i = 0; i <= numYTicks; i++) {
        const value = minValue + (valueRange * i / numYTicks);
        const y = scaleY(value);

        ctx.beginPath();
        ctx.moveTo(margin.left, y);
        ctx.lineTo(width - margin.right, y);
        ctx.stroke();

        ctx.fillStyle = '#666';
        ctx.font = '12px Arial';
        ctx.textAlign = 'right';
        ctx.fillText(value.toFixed(3), margin.left - 10, y + 4);
    }

    // Draw x-axis ticks
    const tickInterval = Math.max(1, Math.floor(partialSums.length / 10));
    for (let i = 0; i < partialSums.length; i += tickInterval) {
        const x = scaleX(partialSums[i].n);
        ctx.fillStyle = '#666';
        ctx.font = '12px Arial';
        ctx.textAlign = 'center';
        ctx.fillText(partialSums[i].n, x, height - margin.bottom + 20);
    }

    // Draw theoretical sum line if available
    if (theoreticalSum !== null && theoreticalSum !== undefined) {
        ctx.strokeStyle = '#28a745';
        ctx.lineWidth = 2;
        ctx.setLineDash([8, 4]);
        ctx.beginPath();
        const sumY = scaleY(theoreticalSum);
        ctx.moveTo(margin.left, sumY);
        ctx.lineTo(width - margin.right, sumY);
        ctx.stroke();
        ctx.setLineDash([]);

        // Label for theoretical sum
        ctx.fillStyle = '#28a745';
        ctx.font = 'bold 12px Arial';
        ctx.textAlign = 'left';
        ctx.fillText(`Sum = ${theoreticalSum.toFixed(4)}`, margin.left + 10, sumY - 10);
    }

    // Draw partial sum line
    ctx.strokeStyle = '#764ba2';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(scaleX(partialSums[0].n), scaleY(partialSums[0].value));
    for (let i = 1; i < partialSums.length; i++) {
        ctx.lineTo(scaleX(partialSums[i].n), scaleY(partialSums[i].value));
    }
    ctx.stroke();

    // Draw partial sum points
    ctx.fillStyle = '#667eea';
    partialSums.forEach((psum, index) => {
        if (index % Math.max(1, Math.floor(partialSums.length / 30)) === 0 || index === partialSums.length - 1) {
            const x = scaleX(psum.n);
            const y = scaleY(psum.value);
            ctx.beginPath();
            ctx.arc(x, y, 4, 0, Math.PI * 2);
            ctx.fill();
        }
    });

    // Update legend
    let legendHTML = '<span style="color: #764ba2;">—</span> Partial Sums | <span style="color: #667eea;">●</span> Data Points';
    if (theoreticalSum !== null) {
        legendHTML += ' | <span style="color: #28a745;">- - -</span> Theoretical Sum';
    }
    document.getElementById('seriesLegend').innerHTML = legendHTML;
}

// Update button listener
document.getElementById('updateSeries').addEventListener('click', updateSeriesVisualization);

// Also update on parameter change
document.querySelectorAll('#series input').forEach(input => {
    input.addEventListener('input', () => {
        clearTimeout(window.seriesUpdateTimeout);
        window.seriesUpdateTimeout = setTimeout(updateSeriesVisualization, 500);
    });
});

// Initial visualizations
updateSequenceVisualization();
updateSeriesVisualization();
