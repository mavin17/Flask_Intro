class Node:
    """Represents a single song element in the playlist."""
    def __init__(self, data):
        self.data = data
        self.next = None

class Playlist:
    """Singly linked list implementation for a song queue."""
    def __init__(self):
        self.head = None
        self.size = 0

    def to_list(self):
        """Converts the linked list into a Python list for display."""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    def is_empty(self):
        """Checks if the playlist has any songs."""
        return self.head is None

    def current_song(self):
        """Returns the data of the song currently playing (the head)."""
        if self.head:
            return self.head.data
        return None
# --- INSERTION METHODS ---

    def insert_at_beginning(self, data):
        """Adds a new song (Node) at the start (O(1))."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1

    def insert_at_end(self, data):
        """Adds a new song (Node) at the end (O(n))."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.size += 1
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        self.size += 1

    def insert_at(self, data, index):
        """Inserts a new song at a specific index."""
        if index < 0 or index > self.size:
            raise IndexError("Index out of bounds.")

        if index == 0:
            self.insert_at_beginning(data)
            return

        new_node = Node(data)
        current = self.head
        position = 0

        while position < index - 1:
            current = current.next
            position += 1

        new_node.next = current.next
        current.next = new_node
        self.size += 1


# --- REMOVAL METHODS ---

    def remove_at_beginning(self):
        """Removes the first node (O(1)) and returns its data."""
        if not self.head:
            return None
        
        removed_data = self.head.data
        self.head = self.head.next
        self.size -= 1
        return removed_data

    def remove_at_end(self):
        """Removes the last node (O(n)) and returns its data."""
        if not self.head:
            return None
        
        if not self.head.next:
            # Single node list
            removed_data = self.head.data
            self.head = None
            self.size -= 1
            return removed_data
        
        current = self.head
        while current.next.next:
            current = current.next
        
        removed_data = current.next.data
        current.next = None  # Detach the last node
        self.size -= 1
        return removed_data

    def remove_at(self, song_title):
        """Removes the first song matching the title (O(n))."""
        current = self.head
        
        # Case 1: Head node matches
        if current and current.data.get('title') == song_title:
            removed_data = current.data
            self.head = current.next
            self.size -= 1
            return removed_data

        # Case 2: Search for the node by title
        prev = None
        while current and current.data.get('title') != song_title:
            prev = current
            current = current.next
        
        if not current:
            return None  # Song not found

        # Unlink the found node
        removed_data = current.data
        prev.next = current.next
        self.size -= 1
        return removed_data

# --- UTILITY METHODS ---

    def search(self, song_title):
        """Searches for a song by title and returns True if found."""
        current = self.head
        while current:
            if current.data.get('title') == song_title:
                return True
            current = current.next
        return False
    
    def display(self):
        """Prints the elements of the playlist for console testing."""
        elements = []
        current = self.head
        while current:
            elements.append(f"{current.data.get('title')} by {current.data.get('artist')}")
            current = current.next
        print("\n".join(elements))
        
