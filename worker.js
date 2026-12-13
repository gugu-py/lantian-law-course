import page from "./public/index.html";
export default {async fetch(request){
const p=new URL(request.url).pathname;
if(!["GET","HEAD"].includes(request.method))return new Response(null,{status:405,headers:{Allow:"GET, HEAD"}});
if(p!=="/" && p!=="/index.html" && p!=="/index")return new Response("Not found",{status:404});
return new Response(request.method==="HEAD"?null:page,{headers:{"Content-Type":"text/html; charset=utf-8","Cache-Control":"no-cache","X-Content-Type-Options":"nosniff","Referrer-Policy":"strict-origin-when-cross-origin"}});
}};
