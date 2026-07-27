document.addEventListener("DOMContentLoaded", function () {

    const searchInput = document.getElementById("search-input");
    const resultsBox = document.getElementById("search-results-box");


    if (!searchInput || !resultsBox) {
        return;
    }


    searchInput.addEventListener("input", function () {

        const query = searchInput.value.trim();


        if (query.length === 0) {

            resultsBox.innerHTML = "";
            resultsBox.style.display = "none";

            return;
        }



        fetch(`/live-search/?q=${query}`)

            .then(response => response.json())

            .then(data => {


                resultsBox.innerHTML = "";


                if (data.results.length === 0) {


                    resultsBox.innerHTML = `
                        <div class="search-item">
                            No results found.
                        </div>
                    `;


                } else {


                    data.results.forEach(item => {


                        const result = document.createElement("a");


                        result.href = item.url;

                        result.classList.add("search-item");


                        if (item.type === "course") {

                            result.innerHTML = `
                                📁 ${item.title}
                            `;

                        } else {

                            result.innerHTML = `
                                📄 ${item.title}
                            `;

                        }


                        resultsBox.appendChild(result);


                    });


                }


                resultsBox.style.display = "block";


            });


    });


});





document.addEventListener("DOMContentLoaded", function () {


    const arrows = document.querySelectorAll(".toggle-arrow");


    arrows.forEach(function (arrow) {


        arrow.addEventListener("click", function () {


            const courseId = this.dataset.course;


            const notes = document.getElementById(
                "notes-" + courseId
            );


            if (notes.classList.contains("notes-hidden")) {


                notes.classList.remove("notes-hidden");

                this.textContent = "▼";


            } else {


                notes.classList.add("notes-hidden");

                this.textContent = "▶";


            }


        });


    });


});





document.addEventListener("DOMContentLoaded", function () {


    const newCourseBtn = document.getElementById(
        "new-course-btn"
    );


    const newCourseForm = document.getElementById(
        "new-course-form"
    );


    const closeCourseForm = document.getElementById(
        "close-course-form"
    );



    if (newCourseBtn && newCourseForm) {


        newCourseBtn.addEventListener(
            "click",
            function () {


                newCourseForm.classList.remove(
                    "course-form-hidden"
                );


                newCourseForm.classList.add(
                    "course-form-visible"
                );


            }
        );


    }




    if (closeCourseForm && newCourseForm) {


        closeCourseForm.addEventListener(
            "click",
            function () {


                newCourseForm.classList.remove(
                    "course-form-visible"
                );


                newCourseForm.classList.add(
                    "course-form-hidden"
                );


            }
        );


    }



});