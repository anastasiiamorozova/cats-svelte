<script>
  import { getContext } from 'svelte';
  import { base } from '$app/paths';
  import Card from '$components/Card.svelte';
  const getFilteredBreeds = getContext('filteredBreeds');
  const getAllBreeds = getContext('allBreeds');
  let filteredBreeds = $derived(getFilteredBreeds?.() || getAllBreeds());
</script>

<ul class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">

  <!-- 🐱 TASK 1: Replace these links with a Card component, passing in props accordingly. The Card component takes props "image", "title", "subtitle", and "description" -->
  {#each filteredBreeds as breed}
    <a href="{base}/cat/{breed.id}">
      <Card
        image={breed.id}
        title={breed.name}
        subtitle={breed.temperament}
        description={breed.description}
      />
    </a>
  {/each}
</ul>
