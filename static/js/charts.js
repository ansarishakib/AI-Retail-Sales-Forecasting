document.addEventListener("DOMContentLoaded", function () {

    // ==========================
    // Sales Trend
    // ==========================

    const salesCanvas = document.getElementById("salesChart");

    if (salesCanvas) {

        new Chart(salesCanvas, {

            type: "line",

            data: {

                labels: monthlyLabels,

                datasets: [{

                    label: "Monthly Sales",

                    data: monthlyValues,

                    borderColor: "#0d6efd",

                    backgroundColor: "rgba(13,110,253,0.2)",

                    borderWidth: 3,

                    fill: true,

                    tension: 0.4

                }]

            },

            options: {

                plugins:{

                    legend:{

                        labels:{

                            font:{

                                size:16

                            }

                        }

                    }

                },

                scales:{

                    x:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    },

                    y:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    }

                }

            }

        });

    }

    // ==========================
    // Promotion Pie Chart
    // ==========================

    const promoCanvas = document.getElementById("promoChart");

    if (promoCanvas) {

        new Chart(promoCanvas, {

            type: "pie",

            data: {

                labels: promoLabels,

                datasets: [{

                    data: promoValues,

                    backgroundColor: [

                        "#198754",

                        "#dc3545"

                    ]

                }]

            },

            options: {

                plugins:{

                    legend:{

                        labels:{

                            font:{

                                size:16

                            }

                        }

                    }

                },

                scales:{

                    x:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    },

                    y:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    }

                }

            }

        });

    }
    // =========================
    // Top Stores
    // =========================

    const storeCanvas = document.getElementById("storeChart");
    console.log(storeCanvas);

    if (storeCanvas) {

        new Chart(storeCanvas, {

            type: "bar",

            data: {

                labels: topStoreLabels,

                datasets: [{

                    label: "Sales",

                    data: topStoreValues,

                    backgroundColor: "#0d6efd"

                }]

            },

            options: {

                plugins:{

                    legend:{

                        labels:{

                            font:{

                                size:16

                            }

                        }

                    }

                },

                scales:{

                    x:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    },

                    y:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    }

                }

            }

        });

    }

    // =========================
    // Top Products
    // =========================

    const productCanvas = document.getElementById("productChart");
    console.log(productCanvas);

    if (productCanvas) {

        new Chart(productCanvas, {

            type: "bar",

            data: {

                labels: topProductLabels,

                datasets: [{

                    label: "Sales",

                    data: topProductValues,

                    backgroundColor: "#198754"

                }]

            },

            options: {

                plugins:{

                    legend:{

                        labels:{

                            font:{

                                size:16

                            }

                        }

                    }

                },

                scales:{

                    x:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    },

                    y:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    }

                }

            }

        });

    }
    // =========================
    // Sales Distribution
    // =========================

    const distributionCanvas = document.getElementById("distributionChart");
    console.log(distributionCanvas);
    if (distributionCanvas) {

        new Chart(distributionCanvas, {

            type: "bar",

            data: {

                labels: salesDistLabels,

                datasets: [{

                    label: "Number of Sales",

                    data: salesDistValues,

                    backgroundColor: "#fd7e14"

                }]

            },

            options: {

                plugins:{

                    legend:{

                        labels:{

                            font:{

                                size:16

                            }

                        }

                    }

                },

                scales:{

                    x:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    },

                    y:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    }

                }

            }

        });

    }
    // =========================
    // Price vs Sales Scatter
    // =========================

    const scatterCanvas = document.getElementById("scatterChart");

    if (scatterCanvas) {

        const scatterData = [];

        for (let i = 0; i < priceData.length; i++) {

            scatterData.push({

                x: priceData[i],

                y: salesData[i]

            });

        }

        new Chart(scatterCanvas, {

            type: "scatter",

            data: {

                datasets: [{

                    label: "Price vs Sales",

                    data: scatterData,

                    backgroundColor: "#6f42c1"

                }]

            },

            options: {

                plugins:{

                    legend:{

                        labels:{

                            font:{

                                size:16

                            }

                        }

                    }

                },

                scales:{

                    x:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    },

                    y:{

                        ticks:{

                            font:{

                                size:14

                            }

                        }

                    }

                }

            }

        });

    }
});