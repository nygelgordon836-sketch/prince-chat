<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PRINCE CHAT - Chat With The World!</title>
<script src="https://cdn.socket.io/4.7.2/socket.io.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:Arial}
body{background:#0a0a1a;color:white;display:flex;justify-content:center}
#app{width:100%;max-width:520px;min-height:100vh;background:#111;display:flex;flex-direction:column}
#header{background:linear-gradient(90deg,#ff4d8d,#7b2ff7,#00d4ff);padding:12px;text-align:center}
.btn{background:linear-gradient(90deg,#ff4d8d,#7b2ff7);color:white;border:none;padding:13px;border-radius:25px;font-weight:900;cursor:pointer;width:100%}
#login{padding:18px}
#login input,#login select{width:100%;padding:12px;border-radius:12px;border:none;margin:7px 0}
.avatarPick{display:flex;gap:8px;justify-content:center;margin:8px 0}
.avatarPick span{font-size:26px;cursor:pointer;padding:5px;border-radius:50%}
.avatarPick span.sel{background:#ff4d8d}
#rooms{display:flex;gap:6px;overflow-x:auto;padding:8px}
.room{white-space:nowrap;background:#222;padding:8px 13px;border-radius:20px;cursor:pointer;font-size:12px}
.room.active{background:#ff4d8d;font-weight:900}
#chat{flex:1;overflow-y:auto;padding:10px;display:flex;flex-direction:column;gap:8px;height:300px}
.msg{max-width:85%;padding:9px 11px;border-radius:14px;font-size:14px}
.me{align-self:flex-end;background:#ff4d8d}.other{align-self:flex-start;background:#2a2a4a}.system{align-self:center;background:#333;font-size:12px}.botMsg{align-self:flex-start;background:linear-gradient(90deg,#ff4d8d,#7b2ff7)}
#onlineList{display:flex;gap:8px;overflow-x:auto;padding:8px;background:#1a1a1a}
.person{min-width:90px;background:#222;border-radius:12px;padding:8px;text-align:center;font-size:11px;cursor:pointer;position:relative}
.person button{width:100%;margin-top:4px;padding:5px;border:none;border-radius:8px;cursor:pointer;font-size:11px}
#videoModal{display:none;position:fixed;top:0;left:0;right:0;bottom:0;background:#000;z-index:99;flex-direction:column}
#remoteVideo{width:100%;flex:1;background:#111;object-fit:cover}
#localVideo{position:absolute;bottom:90px;right:10px;width:120px;height:160px;border:2px solid #ff4d8d;border-radius:12px;object-fit:cover}
#callControls{display:flex;justify-content:center;gap:12px;padding:16px;background:#111}
.cbtn{width:60px;height:60px;border-radius:50%;border:none;font-size:22px;cursor:pointer}
#incoming{display:none;position:fixed;top:30%;left:50%;transform:translateX(-50%);background:#222;border:2px solid #ff4d8d;padding:20px;border-radius:16px;z-index:100;text-align:center;width:90%;max-width:350px}
#inputRow{display:flex;gap:8px;padding:10px;background:#1a1a1a}
#input{flex:1;padding:12px;border-radius:25px;border:none;outline:none}
#searchBox{width:100%;padding:12px;border-radius:25px;border:none;outline:none;background:#222;color:white;font-size:14px}
#profileModal{display:none;position:fixed;top:0;left:0;right:0;bottom:0;background:rgba(0,0,0,0.8);z-index:200;justify-content:center;align-items:center}
</style>
</head>
<body>
<div id="app">
<div id="header"><h1>PRINCE CHAT</h1><p>Video - Audio - Chat - Friends - Languages - FREE! | <span id="online">0 Online</span></p></div>
<div id="login">
<h2 style="text-align:center">Welcome Boss!</h2>
<input id="username" placeholder="Your name...">
<select id="country"><option>Kenya</option><option>Tanzania</option><option>Uganda</option><option>Nigeria</option><option>South Africa</option><option>USA</option><option>UK</option><option>France</option><option>Germany</option><option>India</option><option>Japan</option><option>Brazil</option><option>UAE</option></select>
<div style="display:flex;gap:8px"><select id="my_lang"><option>Swahili</option><option>English</option><option>French</option><option>Spanish</option><option>Arabic</option><option>Sheng</option></select><select id="learn_lang"><option>English</option><option>Swahili</option><option>French</option><option>Spanish</option><option>Arabic</option><option>German</option></select></div>
<p style="font-size:12px;text-align:center">I Speak: Left | I Want To Learn: Right</p>
<p style="text-align:center">Choose Avatar:</p>
<div class="avatarPick"><span class="sel" onclick="pickAvatar(this)">😎</span><span onclick="pickAvatar(this)">👑</span><span onclick="pickAvatar(this)">💃</span><span onclick="pickAvatar(this)">🔥</span><span onclick="pickAvatar(this)">🎮</span><span onclick="pickAvatar(this)">🌍</span><span onclick="pickAvatar(this)">💖</span><span onclick="pickAvatar(this)">🦁</span></div>
<button class="btn" onclick="joinChat()">JOIN PRINCE CHAT - FREE!</button>
</div>
<div id="chatUI" style="display:none;flex-direction:column;flex:1">
<div id="rooms">{% for room in rooms %}<div class="room {% if loop.first %}active{% endif %}" onclick="switchRoom('{{room}}',this)">{{room}}</div>{% endfor %}</div>
<div style="padding:8px 10px"><input id="searchBox" placeholder="🔍 Search watu kwa jina au nchi..." oninput="filterPeople()"></div>
<div style="padding:0 10px;font-size:12px;color:#ff8ab5">People Online - Search hapo juu, Finya mtu kuona Profile yake!</div>
<div id="onlineList"></div>
<div id="chat"></div>
<div id="typing" style="font-size:12px;color:#ff8ab5;padding:0 10px;height:16px"></div>
<div id="inputRow"><input id="input" placeholder="Type message... or click someone above to call!" onkeypress="if(event.key=='Enter')sendMsg()"><button onclick="sendMsg()" style="width:50px;height:50px;border-radius:50%;border:none;background:#ff4d8d;color:white;font-size:20px">➤</button></div>
<div style="padding:8px;text-align:center;font-size:12px"><b>Language Exchange:</b> Teach them your language! | Type @Prince</div>
</div>
</div>
<div id="profileModal" onclick="if(event.target.id=='profileModal') closeProfile()">
<div style="background:#222;padding:20px;border-radius:20px;width:90%;max-width:340px;text-align:center;border:2px solid #ff4d8d">
<div id="pAvatar" style="font-size:70px">😎</div>
<h2 id="pName">Name</h2>
<p id="pCountry" style="color:#aaa">Kenya</p>
<p id="pLang" style="margin:8px 0;color:#ff8ab5"></p>
<p><span style="color:#00ff88">🟢 Online Now</span> • <span id="pStatus">Active</span></p>
<div style="display:flex;gap:8px;margin-top:14px">
<button onclick="profileCall('video')" style="flex:1;padding:12px;border:none;border-radius:12px;background:#ff4d8d;color:white;font-weight:900">📹 Video</button>
<button onclick="profileCall('audio')" style="flex:1;padding:12px;border:none;border-radius:12px;background:#00d4ff;font-weight:900">🎧 Audio</button>
</div>
<button onclick="profileHi()" style="width:100%;margin-top:8px;padding:12px;border:none;border-radius:12px;background:#333;color:white">👋 Say Hi</button>
<button onclick="closeProfile()" style="width:100%;margin-top:8px;padding:10px;border:none;border-radius:12px;background:transparent;color:#aaa">Close</button>
</div>
</div>
<div id="videoModal">
<div style="padding:10px;text-align:center;background:#111"><b id="callWith">Video Call...</b> • <span id="callTimer">00:00</span> • FREE</div>
<video id="remoteVideo" autoplay playsinline></video>
<video id="localVideo" autoplay muted playsinline></video>
<div id="callControls">
<button class="cbtn" style="background:#333;color:white" onclick="toggleMic()">🎤</button>
<button class="cbtn" style="background:#333;color:white" onclick="toggleCam()">📹</button>
<button class="cbtn" style="background:red;color:white" onclick="endCall()">📞❌</button>
<button class="cbtn" style="background:#00ff88" onclick="switchToAudio()">🎧</button>
</div>
</div>
<div id="incoming">
<div id="incomingAvatar" style="font-size:60px">😎</div>
<h3 id="incomingName">Someone is calling...</h3>
<p id="incomingType">Video Call</p>
<div style="display:flex;gap:10px;margin-top:12px"><button onclick="acceptCall()" style="flex:1;padding:14px;border:none;border-radius:12px;background:#00ff88;font-weight:900">ACCEPT</button><button onclick="rejectCall()" style="flex:1;padding:14px;border:none;border-radius:12px;background:red;color:white;font-weight:900">DECLINE</button></div>
</div>
<script>
let socket, username='', avatar='😎', country='Kenya', curRoom='World Chat', my_lang='Swahili', learn_lang='English';
let pc=null, localStream=null, currentCallSid=null, callType='video', callStartTime=null, callTimerInt=null, micOn=true, camOn=true;
let allOnlineUsers=[], currentProfile=null;
function pickAvatar(el){document.querySelectorAll('.avatarPick span').forEach(s=>s.classList.remove('sel'));el.classList.add('sel');avatar=el.textContent;}
function joinChat(){
 username=document.getElementById('username').value.trim()||'Guest'+Math.floor(Math.random()*1000);
 country=document.getElementById('country').value; my_lang=document.getElementById('my_lang').value; learn_lang=document.getElementById('learn_lang').value;
 document.getElementById('login').style.display='none'; document.getElementById('chatUI').style.display='flex';
 socket=io();
 socket.on('connect',()=>socket.emit('join',{username,room:curRoom,avatar,country,my_lang,learn_lang}));
 socket.on('message',d=>addMsg(d));
 socket.on('history',msgs=>msgs.forEach(m=>addMsg(m)));
 socket.on('online_count',d=>document.getElementById('online').textContent=d.count+' Online');
 socket.on('online_list',list=>{allOnlineUsers=list; renderOnline(list);});
 socket.on('typing',d=>{document.getElementById('typing').textContent=d.user+' is typing...';setTimeout(()=>document.getElementById('typing').textContent='',1500);});
 socket.on('incoming_call',d=>{currentCallSid=d.from_sid;callType=d.type;document.getElementById('incomingAvatar').textContent=d.from_avatar;document.getElementById('incomingName').textContent=d.from_name+' is calling you...';document.getElementById('incomingType').textContent=d.type=='video'?'Video Call':'Audio Call';document.getElementById('incoming').style.display='block';});
 socket.on('call_accepted',async()=>{await createOffer();});
 socket.on('call_rejected',()=>{alert('Person declined the call');});
 socket.on('call_signal',async d=>{if(d.signal.type=='offer'){await createAnswer(d.from_sid,d.signal);}else if(d.signal.candidate){try{await pc.addIceCandidate(d.signal.candidate);}catch(e){}}});
 socket.on('call_ended',()=>{closeCall();});
 document.getElementById('input').addEventListener('input',()=>socket.emit('typing',{}));
}
function addMsg(d){let chat=document.getElementById('chat');let div=document.createElement('div');div.className='msg '+(d.system?'system':d.is_bot?'botMsg':d.user==username?'me':'other');div.innerHTML=`<b>${d.avatar} ${d.user}</b> <small>${d.time||''} ${d.country||''}</small><br>${d.msg}`;chat.appendChild(div);chat.scrollTop=9999;}
function sendMsg(){let inp=document.getElementById('input');let msg=inp.value.trim();if(!msg)return;socket.emit('send_message',{msg});inp.value='';}
function switchRoom(room,el){document.querySelectorAll('.room').forEach(r=>r.classList.remove('active'));el.classList.add('active');curRoom=room;document.getElementById('chat').innerHTML='';socket.emit('join',{username,room,avatar,country,my_lang,learn_lang});}
function filterPeople(){
 let q=document.getElementById('searchBox').value.toLowerCase().trim();
 if(!q){ renderOnline(allOnlineUsers); return; }
 let filtered=allOnlineUsers.filter(u => (u.name||'').toLowerCase().includes(q) || (u.country||'').toLowerCase().includes(q) || (u.my_lang||'').toLowerCase().includes(q));
 renderOnline(filtered);
}
function renderOnline(list){
 let box=document.getElementById('onlineList');box.innerHTML='';
 let shown=0;
 list.forEach(u=>{
  if(u.name==username) return;
  shown++;
  let d=document.createElement('div');d.className='person';
  d.onclick=()=>showProfile(u);
  d.innerHTML=`<div style="position:relative;display:inline-block"><div style="font-size:30px">${u.avatar}</div><span style="position:absolute;bottom:0;right:0;width:12px;height:12px;background:#00ff88;border-radius:50%;border:2px solid #222"></span></div><br><b>${u.name}</b><br><span style="color:#00ff88;font-size:10px">🟢 Online</span><br>${u.country}<br><small>${u.my_lang} - ${u.learn_lang}</small><br><button style="background:#ff4d8d;color:white" onclick="event.stopPropagation();callUser('${u.sid}','video')">Video</button><button style="background:#00d4ff" onclick="event.stopPropagation();callUser('${u.sid}','audio')">Audio</button><button style="background:#333;color:white" onclick="event.stopPropagation();sayHi('${u.name}')">Hi</button>`;
  box.appendChild(d);
 });
 if(shown==0){
   let q=document.getElementById('searchBox')?.value;
   box.innerHTML = q ? '<p style="font-size:12px;padding:10px">Hakuna mtu anaitwa "'+q+'" - Jaribu jina lingine!</p>' : '<p style="font-size:12px;padding:10px">Waiting for people... Share your link to invite friends!</p>';
 }
}
function showProfile(u){
 currentProfile=u;
 document.getElementById('pAvatar').textContent=u.avatar;
 document.getElementById('pName').textContent=u.name;
 document.getElementById('pCountry').textContent=u.country+' | Speaks '+u.my_lang+' | Wants '+u.learn_lang;
 document.getElementById('pLang').textContent='👤 '+u.name+' - Profile';
 document.getElementById('profileModal').style.display='flex';
}
function closeProfile(){document.getElementById('profileModal').style.display='none';}
function profileCall(type){closeProfile(); if(currentProfile) callUser(currentProfile.sid,type);}
function profileHi(){closeProfile(); if(currentProfile) sayHi(currentProfile.name);}
function sayHi(name){document.getElementById('input').value='Hi '+name+'! I am from '+country+', I can teach you '+my_lang+'!';sendMsg();}
async function callUser(sid,type){callType=type;currentCallSid=sid;socket.emit('call_user',{target_sid:sid,type});alert((type=='video'?'Video':'Audio')+' Call is being sent... Wait for them to accept!');}
async function acceptCall(){document.getElementById('incoming').style.display='none';socket.emit('accept_call',{caller_sid:currentCallSid});document.getElementById('videoModal').style.display='flex';document.getElementById('callWith').textContent=(callType=='video'?'Video Call':'Audio Call')+' - Connecting...';startTimer();}
function rejectCall(){document.getElementById('incoming').style.display='none';socket.emit('reject_call',{caller_sid:currentCallSid});}
async function createOffer(){
 document.getElementById('videoModal').style.display='flex';startTimer();
 localStream=await navigator.mediaDevices.getUserMedia({video:callType=='video',audio:true});
 document.getElementById('localVideo').srcObject=localStream;
 pc=new RTCPeerConnection({iceServers:[{urls:'stun:stun.l.google.com:19302'}]});
 localStream.getTracks().forEach(t=>pc.addTrack(t,localStream));
 pc.ontrack=e=>document.getElementById('remoteVideo').srcObject=e.streams[0];
 pc.onicecandidate=e=>{if(e.candidate) socket.emit('call_signal',{target_sid:currentCallSid,signal:{candidate:e.candidate}});};
 let offer=await pc.createOffer();await pc.setLocalDescription(offer);
 socket.emit('call_signal',{target_sid:currentCallSid,signal:{type:'offer',sdp:offer.sdp}});
}
async function createAnswer(fromSid,offer){
 currentCallSid=fromSid;
 localStream=await navigator.mediaDevices.getUserMedia({video:callType=='video',audio:true});
 document.getElementById('localVideo').srcObject=localStream;
 pc=new RTCPeerConnection({iceServers:[{urls:'stun:stun.l.google.com:19302'}]});
 localStream.getTracks().forEach(t=>pc.addTrack(t,localStream));
 pc.ontrack=e=>document.getElementById('remoteVideo').srcObject=e.streams[0];
 pc.onicecandidate=e=>{if(e.candidate) socket.emit('call_signal',{target_sid:currentCallSid,signal:{candidate:e.candidate}});};
 await pc.setRemoteDescription(new RTCSessionDescription({type:'offer',sdp:offer.sdp}));
 let ans=await pc.createAnswer();await pc.setLocalDescription(ans);
 socket.emit('call_signal',{target_sid:currentCallSid,signal:{type:'answer',sdp:ans.sdp}});
 document.getElementById('callWith').textContent='Connected! Talk boss!';
}
function toggleMic(){micOn=!micOn;if(localStream) localStream.getAudioTracks().forEach(t=>t.enabled=micOn);}
function toggleCam(){camOn=!camOn;if(localStream) localStream.getVideoTracks().forEach(t=>t.enabled=camOn);}
function switchToAudio(){if(localStream) localStream.getVideoTracks().forEach(t=>t.enabled=false);alert('Now Audio Only');}
function endCall(){if(currentCallSid) socket.emit('end_call',{target_sid:currentCallSid});closeCall();}
function closeCall(){document.getElementById('videoModal').style.display='none';document.getElementById('incoming').style.display='none';if(pc) pc.close();if(localStream) localStream.getTracks().forEach(t=>t.stop());clearInterval(callTimerInt);alert('Call ended. Thanks for using Prince Chat!');}
function startTimer(){callStartTime=Date.now();clearInterval(callTimerInt);callTimerInt=setInterval(()=>{let s=Math.floor((Date.now()-callStartTime)/1000);let m=Math.floor(s/60);document.getElementById('callTimer').textContent=String(m).padStart(2,'0')+':'+String(s%60).padStart(2,'0');},1000);}
</script>
</body>
</html>
