import "./index.css"
import { StartPage } from "./pages/startPage";
import { GamePage } from "./pages/gamePage";
import { createHashRouter, RouterProvider } from "react-router"
import { GameProvider } from "./components/gameProvider";

const router = createHashRouter([
  {
    path: "/",
    element: <StartPage />
  },
  {
    path: "/game",
    element: <GamePage />
  },
]);

function App() {
  return (
    <>
      <GameProvider>
        <RouterProvider router={router} />
      </GameProvider>
    </>
  )
}

export default App
