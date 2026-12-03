// Shrinks a photo in the browser before upload: longest side 1600px, JPEG quality 0.92, at most ~1 MB. Typically 400-800 KB.
(function () {
  window.BGCPhotos = {
    MAX_PER_CHALLENGE: 6,
    async shrink(file, maxSide = 1600) {
      if (!/^image\//.test(file.type)) throw new Error("That is not an image.");
      let bmp;
      try { bmp = await createImageBitmap(file, { imageOrientation: "from-image" }); }
      catch (e) { throw new Error("This browser could not read that image. Try a JPEG or PNG."); }
      const scale = Math.min(1, maxSide / Math.max(bmp.width, bmp.height));
      const canvas = document.createElement("canvas");
      canvas.width = Math.round(bmp.width * scale);
      canvas.height = Math.round(bmp.height * scale);
      canvas.getContext("2d").drawImage(bmp, 0, 0, canvas.width, canvas.height);
      if (bmp.close) bmp.close();
      let q = 0.92, blob;
      do {
        blob = await new Promise((res) => canvas.toBlob(res, "image/jpeg", q));
        q -= 0.1;
      } while (blob && blob.size > 1024 * 1024 && q > 0.5);
      if (!blob) throw new Error("Could not shrink that image.");
      return blob;
    },
  };
})();
