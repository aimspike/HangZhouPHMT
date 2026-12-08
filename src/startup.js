/* Startup spans the whole self-contained download, initialization and first
   visible frames. Network time and background tabs are not graphics failures. */
(function(){
 'use strict';
 var $=function(id){return document.getElementById(id);},last=performance.now(),active=0;
 $('sidebar').hidden=true;$('settings').setAttribute('aria-expanded','false');
 var boot=window.houseBoot={ready:false,failed:false,stage:'download',documentReady:false,activeMs:0,slow:false,error:null};
 function loading(text){if(!boot.ready&&!boot.failed){$('loading').style.display='block';$('loading').textContent=text;}}
 boot.phase=function(stage){boot.stage=stage;active=0;last=performance.now();loading(stage==='download'||stage==='resources'?'正在加载当前户型资源…':stage==='scene'?'正在构建三维模型…':'正在准备首帧画面…');};
 boot.resourceProgress=function(state){if(!boot.ready)loading((boot.stage==='resources'?'正在加载当前户型':'正在准备模型与光照')+' · 已下载 '+(state.bytes/1048576).toFixed(1)+' MB'+(state.pending?'，'+state.pending+' 项处理中…':''));};
 boot.resourceLoading=function(text){$('loading').style.display='block';$('loading').textContent=text;};
 boot.resourceDone=function(){if(boot.ready&&!boot.failed)$('loading').style.display='none';};
 boot.resourceError=function(text){window.showHouseError(text);};
 boot.complete=function(){if(boot.failed)return;boot.ready=true;boot.stage='ready';boot.activeMs=active;$('loading').style.display='none';$('error').style.display='none';};
 boot.recover=function(){boot.failed=false;boot.error=null;boot.stage=boot.ready?'ready':'first-frame';active=0;last=performance.now();$('error').style.display='none';};
 window.showHouseError=function(message){boot.failed=true;boot.stage='failed';boot.error=message;$('loading').style.display='none';$('error').style.display='flex';$('errorText').textContent=message;};
 $('retryView').onclick=function(){location.reload();};
 $('openSafePlan').onclick=function(){$('error').style.display='none';$('safePlan').style.display='block';};
 window.addEventListener('error',function(event){if(!boot.ready)window.showHouseError('三维初始化出错：'+(event.message||'未知错误')+'。可重新加载或查看平面图。');});
 document.addEventListener('DOMContentLoaded',function(){boot.documentReady=true;active=0;last=performance.now();});
 document.addEventListener('visibilitychange',function(){last=performance.now();});
 var timer=setInterval(function(){
  var now=performance.now(),dt=now-last;last=now;
  if(boot.ready||boot.failed){clearInterval(timer);return;}
  // Streaming HTML can spend minutes between the shell and the main script.
  // Do not start a graphics watchdog until parsing is complete and visible.
  if(document.readyState==='loading'){boot.stage='download';boot.slow=true;loading('正在加载户型页面，请稍候…');return;}
  if(window.houseResources?.diagnostics.pending){active=0;return;}
  if(document.hidden)return;
  active+=dt;boot.activeMs=active;
  if(active>15000){boot.slow=true;loading('三维画面准备中，首次打开可能需要更长时间…');}
  if(active>60000)window.showHouseError('三维初始化长时间未完成。可重新加载，或先查看平面图。');
 },1000);
 boot.phase('download');
})();
