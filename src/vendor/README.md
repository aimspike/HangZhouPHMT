# 本地解压器

`pako-inflate-2.1.0.min.js`逐字节来自上游固定tag：
https://github.com/nodeca/pako/blob/2.1.0/dist/pako_inflate.min.js

用途：在WebGL1/旧WebView中解码模型包内置的zlib流，不依赖静态托管对`.bin`启用gzip或浏览器DecompressionStream。构建后合入同站common hash资源，不发第三方网络请求。`pako-LICENSE`来自同tag的LICENSE；保留代码中的MIT/Zlib许可声明。更新版本时必须重跑模型原字节往返、缺扩展/WebKit与同机位像素检查。
