<script>
  import "../app.css";
  import { setContext } from "svelte";
  import Header from "../components/Header.svelte";
  import Footer from "../components/Footer.svelte";

  // Props
  let { data, children } = $props();
  let breeds = data.breeds;

  setContext('allBreeds', () => breeds);
  setContext('filteredBreeds', () => breeds);
</script>

<Header />

<main class="container flex justify-center w-full mx-auto mt-40 mb-8">
  {@render children()}
</main>

<Footer />
