<script>
  import { assets } from '$app/paths';
  let { searchId, altText } = $props();

  import CatIcon from '$lib/svg/cat.svg?component';
  let fillColorOptions = ["#66c2a5","#fc8d62","#8da0cb","#e78ac3","#a6d854","#ffd92f","#e5c494","#b3b3b3"];
  let fill = fillColorOptions[Math.floor(Math.random() * fillColorOptions.length)];

  let imgError = $state(false);
</script>

<div class="relative w-full aspect-w-4 aspect-h-3 flex items-center justify-center">
  {#if imgError}
    <div class="absolute inset-0 flex items-center justify-center">
      <CatIcon fill={fill} width="50%" height="50%" />
    </div>
  {:else}
    <img
      src="{assets}/cats/{searchId}.jpg"
      alt={altText}
      class="object-cover w-full h-full"
      onerror={() => imgError = true}
    />
  {/if}
</div>
