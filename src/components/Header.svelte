<script>
  import "../app.css";
  import { base, assets } from '$app/paths';
</script>

<div class="header-container fixed w-full z-10 py-0 my-0 top-0">
  <div class="w-full flex flex-col items-center bg-white px-4 py-4 border-b border-gray-200">
    <img src="{assets}/logo.jpeg" alt="Logo" class="h-16 mb-2" />
    <div class="flex items-center gap-4">
      <a href="{base}/" class="text-black hover:text-gray-500">Home</a>
      <a href="{base}/charts" class="text-black hover:text-gray-500">Charts</a>
      <a href="{base}/quiz" class="text-black hover:text-gray-500">Quiz</a>
    </div>
  </div>
</div>
