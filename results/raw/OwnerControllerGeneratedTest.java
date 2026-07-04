import static org.mockito.Mockito.*;
import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.util.Optional;

@ExtendWith(MockitoExtension.class)
class OwnerControllerGeneratedTest {

    @Mock
    private OwnerRepository ownerRepository;

    @InjectMocks
    private OwnerController ownerController;

    @Test
    void testProcessCreationForm() {
        Owner owner = new Owner();
        owner.setId(1);
        owner.setFirstName("John");
        owner.setLastName("Doe");

        BindingResult result = mock(BindingResult.class);
        when(result.hasErrors()).thenReturn(false);

        RedirectAttributes redirectAttributes = mock(RedirectAttributes.class);

        String resultView = ownerController.processCreationForm(owner, result, redirectAttributes);
        verify(ownerRepository, times(1)).save(owner);
        assertEquals("redirect:/owners/1", resultView);
    }

    @Test
    void testProcessUpdateOwnerForm() {
        Owner owner = new Owner();
        owner.setId(1);
        owner.setFirstName("John");
        owner.setLastName("Doe");

        when(ownerRepository.findById(1)).thenReturn(Optional.of(owner));

        BindingResult result = mock(BindingResult.class);
        when(result.hasErrors()).thenReturn(false);

        RedirectAttributes redirectAttributes = mock(RedirectAttributes.class);

        String resultView = ownerController.processUpdateOwnerForm(owner, result, 1, redirectAttributes);
        verify(ownerRepository, times(1)).save(owner);
        assertEquals("redirect:/owners/1", resultView);
    }

    @Test
    void testProcessFindForm() {
        int page = 1;
        String lastName = "Smith";

        Page<Owner> pageResult = mock(Page.class);
        when(ownerRepository.findByLastNameStartingWith(lastName, PageRequest.of(page - 1, 5))).thenReturn(pageResult);

        Owner owner = new Owner();
        owner.setLastName(lastName);

        Model model = mock(Model.class);

        String resultView = ownerController.processFindForm(page, owner, mock(BindingResult.class), model);
        verify(ownerRepository, times(1)).findByLastNameStartingWith(lastName, PageRequest.of(page - 1, 5));
        assertEquals("owners/ownersList", resultView);
    }

    @Test
    void testShowOwner() {
        int ownerId = 1;
        Owner owner = new Owner();
        owner.setId(ownerId);
        owner.setFirstName("John");
        owner.setLastName("Doe");

        when(ownerRepository.findById(ownerId)).thenReturn(Optional.of(owner));

        ModelAndView modelAndView = ownerController.showOwner(ownerId);
        assertNotNull(modelAndView);
        assertEquals("owners/ownerDetails", modelAndView.getViewName());
        assertEquals(owner, modelAndView.getModel().get("owner"));
    }
}