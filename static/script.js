// // geting html elements
const urlinput=document.getElementById("url-input");
const shortenbutton=document.getElementById("shorten-btn");
const resultdiv=document.getElementById("result");




shortenbutton.addEventListener("click",async function(){
    
    // get the url entered by user
    const original_url=urlinput.value.trim();

    resultdiv.innerHTML=""


    // check if input is empty
    if (!original_url){
            resultdiv.innerHTML=`
            <p class="error-message">
                please enter  a URL
            </p>
            `;
            return;
        }

        shortenbutton.disabled=true;
        shortenbutton.textContent='shortening............'
    
        // show loading message

    
        try {
                //send request to fastapi
                const response=await fetch("/api/shorten",{
                        method:"POST",
                        headers:{
                                "Content-Type":"application/json"
                            },
                            body:JSON.stringify({
                                    url:original_url
                                })
                    
                            });
                    
                            // convert response to javascript object
                            const data=await response.json();
                    
                            // /check for errors from fastapi
                            if(!response.ok){

                            throw new Error(
                                    data.detail[0].msg
                                );
                            }
            // display shortened URL
            resultdiv.innerHTML=`
            <p>your shortened URL:</p>
            <div class="result-link">
                <a href="${data.short_url}" target="_blank">${data.short_url}</a>

                
                <button class="copy-btn" id="copy-btn">Copy</button>

                <p id="copy-message" class="success-message"></p>
            </div>
            `;

            const copybutton=document.getElementById("copy-btn")
            const copymessage=document.getElementById("copy-message")

            copybutton.addEventListener("click",async function(){
                try{
                    await navigator.clipboard.writeText(data.short_url);
                    copybutton.textContent="Copied!";
                    copymessage.textContent="Link copied successfully";

                }
                catch (error){
                    copymessage.textContent="could not copy .please copy the url manually.";
                }
            });
        }
        catch (error){
                // display error message
                // resultdiv.textContent=error.message;
                resultdiv.innerHTML=`
                <p class="error-message">
                    ${error.message}
                </p>
                
                `;
            }finally{
                shortenbutton.disabled=false;
                shortenbutton.textContent="Shorten URL";
            }
        });
// shortenbutton.addEventListener("click",async function () {
        //     const original_url=urlinput.value.trim()
        
        //     if(!original_url){
        //         resultdiv.textContent="please enter a URL"
        //     }
        
        //     resultdiv.textContent="Shortening your URL....."
        
        //     try{
        //         // send request to fastapi
        //         const result=await fetch("/api/shorten",{
        //             method:"POST",
        //             headers:{
        //                 "Content-Type":"application/Json"
        //             },
        //             body:JSON.stringify({ //converts js object into json string 
        //                 url:original_url
        //             })
                    
        //             // again converting json string to js object
                    
        //         })
        //         const data=await result.json()
        
        //         // check error from fastapi 
        //         if (result.ok){
        //             throw new error(
        //                 data.detail || "something went wrong"
        //             );
        //         }
        //         resultdiv.innerHTML=`
        //         <p>Your Shortened URL :</p>
        //         <a href=${data.short_url} target="_blank">${data.short_url}</a>
        //         `
        //     }
        //     catch (error){
        //         resultdiv.textContent=error.message;
        //     }
        // });